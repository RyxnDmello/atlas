from time import perf_counter
from collections.abc import Generator, Iterator

from app.core.logging import get_logger
from app.schemas.generation import Citation

from app.pipeline.generation.sources import Source
from app.pipeline.generation.input import assemble
from app.pipeline.generation.provider import LLMProvider
from app.pipeline.generation.prompt import AskScope, build
from app.pipeline.generation.citations import CitationParser

from app.errors.generation import GenerationError

logger = get_logger(__name__)


class GroundedStream(Iterator[str]):
    def __init__(self, provider: LLMProvider, question: str, sources: tuple[Source, ...], scope: AskScope = AskScope.FILE) -> None:
        """Capture bound sources; yielded text is provisional until successful exhaustion.

        Consume once and close on early exit. Citations become available only after
        exhaustion; any later failure invalidates all previously yielded text.
        """
        if not question.strip() or not isinstance(scope, AskScope):
            raise GenerationError()

        self.provider = provider
        self.question = question
        self.parser = CitationParser(sources)
        self.sources = sources
        self.scope = scope
        self.fallback = scope.value
        self.prompt, contexts = build(question, sources, scope)
        self.contexts = tuple(contexts)
        self._citations: list[Citation] | None = None
        self.iterator = self._run()

    def __iter__(self) -> "GroundedStream":
        """Return this single-use stream."""
        return self

    def __next__(self) -> str:
        """Yield the next clean provisional delta or propagate a sanitized failure."""
        return next(self.iterator)

    def close(self) -> None:
        """Release provider resources on early exit without promoting partial output to success."""
        self.iterator.close()

    @property
    def citations(self) -> list[Citation]:
        """Return final trusted citations only after successful stream exhaustion."""
        if self._citations is None:
            raise GenerationError()

        return list(self._citations)

    def _run(self) -> Generator[str, None, None]:
        """Coordinate prompt, provider, parser, semantic validation, and owned iterator cleanup."""
        started = perf_counter()
        category = "failed"
        citations: list[Citation] = []
        try:
            if not self.sources:
                yield self.fallback
            else:
                contexts = list(self.contexts)
                assembled = assemble(self.prompt, contexts)
                logger.info(
                    "Grounded input sources=%d context_characters=%d "
                    "input_characters=%d input_utf8_bytes=%d",
                    len(self.sources), sum(map(len, contexts)),
                    len(assembled), len(assembled.encode("utf-8")),
                )
                stream = self.provider.stream_generate(self.prompt, contexts)
                position = 0
                matches = True
                substantive = False
                try:
                    for delta in stream:
                        clean = self.parser.feed(delta)
                        if clean:
                            substantive = substantive or bool(clean.strip())
                            matches = matches and clean == self.fallback[position:position + len(
                                clean)]
                            position += len(clean)

                            yield clean

                    tail = self.parser.finish()
                    if tail:
                        substantive = substantive or bool(tail.strip())
                        matches = matches and tail == self.fallback[position:position + len(
                            tail)]
                        position += len(tail)

                        yield tail

                    citations = self.parser.citations
                    fallback = matches and position == len(self.fallback)
                    if not substantive or (fallback and citations) or (not fallback and not citations):
                        raise GenerationError()
                finally:
                    close = getattr(stream, "close", None)
                    if close is not None:
                        close()

            self._citations = citations
            category = "completed"
        except GeneratorExit:
            category = "cancelled"
            raise
        except GenerationError:
            raise
        except Exception:
            raise GenerationError() from None
        finally:
            logger.info(
                "Grounded generation category=%s sources=%d citations=%d indexes=%s elapsed=%.3fs",
                category, len(self.sources), len(citations),
                [citation.index for citation in citations], perf_counter() -
                started,
            )
