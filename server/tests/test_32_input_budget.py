"""Offline Gemini input preflight: exact Unicode, budget boundaries and SDK mock transport."""
import os
from unittest import TestCase
from unittest.mock import patch
from contextlib import ExitStack
from types import SimpleNamespace

from app.pipeline.generation.sources import bind
from app.pipeline.generation.prompt import AskScope
from app.pipeline.generation.grounded import GroundedStream
from app.pipeline.generation.gemini import GeminiFlashProvider

from app.schemas.scope import AuthorizedFileScope, FileSource
from app.errors.generation import GenerationError, GenerationInputLimitError

from tests.test_09_grounded_generation import source
from tests.test_08_generation import start, delta, completed


class InputBudgetTests(TestCase):
    def setUp(self):
        """Replace only the SDK boundary, using an explicitly injected test ceiling."""
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        self.stack.enter_context(patch.dict(os.environ, {
                                 'GEMINI_API_KEY': 'test-only', 'GEMINI_MODEL': 'test-model', 'GEMINI_MAX_INPUT_TOKENS': '100', 'GEMINI_MAX_OUTPUT_TOKENS': '73'}))
        self.factory = self.stack.enter_context(
            patch('app.pipeline.generation.gemini.genai.Client'))
        self.client = self.factory.return_value.__enter__.return_value
        self.count = self.client.models.count_tokens
        self.count.return_value.total_tokens = 100
        self.response = self.client.interactions.create.return_value
        self.response.__enter__.return_value = self.response
        self.response.__iter__.side_effect = lambda: iter(
            [start(), delta('Answer[[cite:0]]'), completed()])
        self.sources = bind(AuthorizedFileScope((FileSource(source().file_id, 'same'),)), [
                            source(text=' café 漢字 😀\nATLAS_BOUNDARY\nverbatim '), source(2, text='second')])

    def test_exact_input_model_and_limits_for_both_scopes(self):
        """Below/equal preserve every byte and model; above rejects before generation."""
        for scope in AskScope:
            for count in (99, 100, 101):
                with self.subTest(scope=scope, count=count):
                    self.client.reset_mock()
                    self.count.return_value.total_tokens = count
                    provider = GeminiFlashProvider()
                    stream = GroundedStream(
                        provider, '¿Question? 😀', self.sources, scope)
                    if count > 100:
                        with self.assertRaises(GenerationInputLimitError) as caught:
                            provider.preflight(
                                stream.prompt, list(stream.contexts))
                        self.assertEqual(caught.exception.status, 413)
                        self.assertEqual(
                            caught.exception.message, 'This question requires more source context than Atlas supports.')
                        self.client.interactions.create.assert_not_called()
                        continue
                    provider.preflight(stream.prompt, list(stream.contexts))
                    self.client.interactions.create.assert_not_called()
                    self.assertEqual(''.join(stream), 'Answer')
                    counted = self.count.call_args.kwargs
                    generated = self.client.interactions.create.call_args.kwargs
                    self.assertEqual(counted['contents'], generated['input'])
                    self.assertEqual(counted['contents'], '\n\n'.join(
                        [*stream.contexts, stream.prompt]))
                    self.assertEqual(counted['model'], generated['model'])
                    self.assertIn(
                        ' café 漢字 😀\nATLAS_BOUNDARY\nverbatim ', generated['input'])
                    self.assertEqual(generated['generation_config'], {
                                     'max_output_tokens': 73})

    def test_invalid_missing_unsupported_counts_and_transport_fail_closed(self):
        """Invalid count responses cannot become fallback or unbounded generation."""
        for value in (None, True, -1, 1.5, '10'):
            with self.subTest(value=value):
                self.count.return_value = SimpleNamespace(total_tokens=value)
                provider = GeminiFlashProvider()
                with self.assertRaises(GenerationError):
                    provider.preflight('q', ['source'])
                with self.assertRaises(GenerationError):
                    list(provider.stream_generate('q', ['source']))
        for error in (AttributeError('unsupported'), RuntimeError('PRIVATE')):
            self.count.side_effect = error
            with self.assertRaises(GenerationError) as caught:
                GeminiFlashProvider().preflight('q', ['source'])
            self.assertNotIn('PRIVATE', str(caught.exception))
        self.client.interactions.create.assert_not_called()
        self.assertEqual(self.factory.return_value.__exit__.call_count, 7)

    def test_unset_limit_uses_approved_default_and_rejects_overflow(self):
        """An omitted override retains the approved ceiling and cannot bypass it."""
        with patch.dict(os.environ, {'GEMINI_MAX_INPUT_TOKENS': ''}):
            provider = GeminiFlashProvider()
            self.assertEqual(provider.config.GEMINI_MAX_INPUT_TOKENS, 12000)
            self.count.return_value.total_tokens = 12001
            with self.assertRaises(GenerationInputLimitError):
                provider.preflight('q', ['source'])
            with self.assertRaises(GenerationError):
                list(provider.stream_generate('q', ['source']))
        self.count.assert_called_once()
        self.client.interactions.create.assert_not_called()

    def test_count_failure_resets_previous_authorization_and_input_model_changes_reject(self):
        """A preflight authorizes only one exact input/model, never later modified content."""
        provider = GeminiFlashProvider()
        provider.preflight('q', ['source'])
        with self.assertRaises(GenerationError):
            list(provider.stream_generate('changed', ['source']))
        provider.config.GEMINI_MODEL = 'changed-model'
        with self.assertRaises(GenerationError):
            list(provider.stream_generate('q', ['source']))
        self.count.side_effect = RuntimeError('PRIVATE')
        with self.assertRaises(GenerationError):
            provider.preflight('q', ['source'])
        with self.assertRaises(GenerationError):
            list(provider.stream_generate('q', ['source']))
        self.client.interactions.create.assert_not_called()

    def test_zero_count_and_success_cleanup(self):
        """A nonnegative integer count can pass and the SDK count client always closes."""
        self.count.return_value.total_tokens = 0
        provider = GeminiFlashProvider()
        provider.preflight('q', ['source'])
        self.factory.return_value.__exit__.assert_called_once()
        self.assertEqual(
            self.factory.call_args.kwargs['http_options'].retry_options.attempts, 0)
