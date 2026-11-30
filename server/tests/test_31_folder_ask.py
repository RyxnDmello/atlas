"""Offline Folder Ask HTTP contract: SQLite, controlled Qdrant vectors and mocked Gemini."""
import os
import asyncio
from uuid import uuid4
from unittest import TestCase
from unittest.mock import patch
from contextlib import ExitStack
from datetime import datetime, timezone
from fastapi.testclient import TestClient

from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, PointStruct, VectorParams

from app.main import app
from app.models.postgres import File, Folder, User

from app.pipeline.storage import Storage
from app.pipeline.folders import resolve
from app.pipeline.retrieval import retrieve_scoped
from app.pipeline.generation.prompt import FOLDER_FALLBACK
from app.pipeline.generation.gemini import GeminiFlashProvider

from app.errors.api import ApiError
from app.errors.generation import GenerationError, GenerationInputLimitError

from tests.test_10_ask import events
from tests.uploads import environment
from tests.test_08_generation import start, delta, completed
from tests.test_09_grounded_generation import Provider, source
from tests.test_28_scoped_retrieval import Provider as Embedder


class FolderAskTests(TestCase):
    def setUp(self):
        """Keep routing, auth, SQL resolution, source binding and SSE real locally."""
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        self.database, self.user, self.headers = self.stack.enter_context(
            environment())
        self.stack.enter_context(
            patch('app.pipeline.folders.postgres', return_value=self.database))
        self.now = datetime.now(timezone.utc)
        self.folder = self.folder_for(self.user.id)
        self.file = self.file_for(self.user.id, self.folder)
        self.provider = Provider(['Supported[[cite:0]]'])
        self.factory = self.stack.enter_context(
            patch('app.routers.folders.GeminiFlashProvider', return_value=self.provider))
        self.search = self.stack.enter_context(patch(
            'app.routers.folders.retrieve_scoped', return_value=[source(7, file_id=self.file)]))
        self.resolve = self.stack.enter_context(
            patch('app.routers.folders.resolve', wraps=resolve))
        self.http = TestClient(app)
        self.stack.callback(self.http.close)
        self.http.headers.update(self.headers)

    def folder_for(self, owner, parent=None):
        """Insert an isolated canonical folder in SQLite only."""
        identifier = uuid4()
        with self.database.session() as session:
            session.add(Folder(id=identifier, owner_id=owner, parent_id=parent,
                        name='same', created_at=self.now, updated_at=self.now))
            session.commit()

        return identifier

    def file_for(self, owner, folder, status='ready'):
        """Insert an isolated canonical file without ingestion or real storage."""
        identifier = uuid4()
        with self.database.session() as session:
            session.add(File(id=identifier, owner_id=owner, folder_id=folder, name='same', original_name='test.md',
                        extension='.md', size_bytes=1, status=status, created_at=self.now, updated_at=self.now))
            session.commit()

        return identifier

    def request(self, folder=None, **body):
        """Dispatch to the actual ASGI application without lifespan or external services."""
        return self.http.post(f'/folders/{folder or self.folder}/ask', json={'question': ' question ', **body})

    def test_success_cross_file_collisions_snapshot_and_headers(self):
        """Use canonical same-name files and colliding chunk indexes in native SSE."""
        other = self.file_for(self.user.id, self.folder)
        self.search.return_value.append(source(7, file_id=other))
        self.provider.deltas = ['A[[ci', 'te:0]] B[[cite:1]]']
        response = self.request()
        wire = events(response.iter_lines())
        self.assertEqual(response.status_code, 200)
        self.assertEqual([name for name, _ in wire], [
                         'answer', 'answer', 'citations', 'done'])
        citations = wire[-2][1]['citations']
        self.assertEqual([(c['index'], c['file_id'], c['file_name'], c['chunk_index'])
                         for c in citations], [(0, str(self.file), 'same', 7), (1, str(other), 'same', 7)])
        self.assertTrue(all(set(c) == {'index', 'file_id', 'file_name', 'chunk_index',
                        'page', 'heading', 'section', 'excerpt'} for c in citations))
        self.resolve.assert_called_once_with(
            self.user.id, self.folder, max_files=100)
        self.assertEqual(self.search.call_args.args[0::2], ('question', 12))
        self.assertEqual(response.headers['cache-control'], 'no-cache')
        self.assertEqual(response.headers['x-accel-buffering'], 'no')
        self.assertTrue(
            response.headers['content-type'].startswith('text/event-stream'))
        self.assertTrue(self.provider.closed)

    def test_auth_before_malformed_json_uuid_and_query_validation(self):
        """Never disclose parsing/ownership failures to unauthenticated callers."""
        with patch('app.routers.validation.current', wraps=__import__('app.pipeline.auth.current', fromlist=['current']).current) as auth:
            response = self.http.post('/folders/not-a-uuid/ask?top_k=1',
                                      content='{', headers={'Authorization': 'Bearer invalid'})
            self.assertEqual(response.status_code, 401)
            auth.assert_called_once()

        self.resolve.assert_not_called()
        self.search.assert_not_called()
        self.factory.assert_not_called()

    def test_question_only_validation_and_no_scope_selectors(self):
        """Reject invalid JSON/UUID and every client scope selector before resolution."""
        bodies = [{}, {'question': ' '}, {'question': 12}, {'question': None}]
        bodies += [{'question': 'q', name: value} for name, value in [
            ('top_k', 12), ('owner_id', str(self.user.id)), ('file_ids', []), ('depth', 1), ('extra', True)]]
        for body in bodies:
            with self.subTest(body=body):
                response = self.http.post(
                    f'/folders/{self.folder}/ask', json=body)
                self.assertEqual(response.status_code, 422)
                self.assertEqual(response.json(), {
                                 'error': 'Invalid request input', 'code': 'UNPROCESSABLE_ENTITY'})
        for path, content in [(f'/folders/{self.folder}/ask', '{'), ('/folders/invalid/ask', '{"question":"q"}'), (f'/folders/{self.folder}/ask?top_k=12', '{"question":"q"}')]:
            self.assertEqual(self.http.post(path, content=content, headers={
                             'Content-Type': 'application/json'}).status_code, 422)
        self.resolve.assert_not_called()
        self.search.assert_not_called()

    def test_foreign_and_missing_are_indistinguishable(self):
        """Authorize owner before retrieval and expose the same safe not-found envelope."""
        owner = uuid4()
        with self.database.session() as session:
            session.add(User(id=owner, name='Other', email='other@example.invalid',
                        password='fake', verified_at=self.now, created_at=self.now, updated_at=self.now))
            session.commit()
        foreign = self.folder_for(owner)
        first, second = self.request(foreign), self.request(uuid4())
        self.assertEqual(first.status_code, 404)
        self.assertEqual((first.status_code, first.json()),
                         (second.status_code, second.json()))
        self.search.assert_not_called()
        self.factory.assert_not_called()

    def test_direct_owned_ready_only(self):
        """Observe the real SQL snapshot excludes descendants, siblings, root and nonready."""
        self.file_for(self.user.id, self.folder, 'processing')
        self.file_for(self.user.id, self.folder, 'deleting')
        self.file_for(self.user.id, self.folder_for(self.user.id, self.folder))
        self.file_for(self.user.id, self.folder_for(self.user.id))
        self.file_for(self.user.id, None)
        self.assertEqual(self.request().status_code, 200)
        self.assertEqual(
            self.search.call_args.args[1].file_ids, frozenset({self.file}))

    def test_exact_100_and_101_limit_without_partial_scope(self):
        """Use actual bounded SQL; overflow stops before search/provider and SSE."""
        for _ in range(99):
            self.file_for(self.user.id, self.folder)
        self.search.return_value = []
        self.assertEqual(self.request().status_code, 200)
        self.assertEqual(len(self.search.call_args.args[1].files), 100)
        self.search.reset_mock()
        self.file_for(self.user.id, self.folder)
        response = self.request()
        self.assertEqual(response.status_code, 409)
        self.assertEqual(response.json()['code'],
                         'FOLDER_SCOPE_LIMIT_EXCEEDED')
        self.search.assert_not_called()
        self.factory.assert_not_called()

    def test_empty_and_zero_hits_bypass_downstream_and_count(self):
        """Both cases return exactly fallback/citations/done without provider construction."""
        self.search.return_value = []
        for folder in (self.folder_for(self.user.id), self.folder):
            wire = events(self.request(folder).iter_lines())
            self.assertEqual(wire, [('answer', {'text': FOLDER_FALLBACK}), ('citations', {
                             'citations': []}), ('done', {'status': 'completed'})])
        self.assertEqual(self.search.call_count, 1)
        self.factory.assert_not_called()

    def test_dependency_binding_and_count_errors_are_precommit_http(self):
        """Do not disguise SQL/retrieval/provenance/count/overflow failure as fallback."""
        for error in [ApiError('Unavailable', 'QDRANT_CONNECTION_FAILED'), ApiError('Invalid', 'INTERNAL_SERVER_ERROR')]:
            self.search.side_effect = error
            response = self.request()
            self.assertEqual((response.status_code, response.json()),
                             (error.status, error.to_dict()))
        self.search.side_effect = None
        self.search.return_value = [source(7, file_id=uuid4())]
        self.assertEqual(self.request().status_code, 502)
        self.factory.assert_not_called()
        self.search.return_value = [source(7, file_id=self.file)]
        for error in (GenerationError(), GenerationInputLimitError()):
            with patch.object(self.provider, 'preflight', side_effect=error):
                response = self.request()
                self.assertEqual(
                    (response.status_code, response.json()), (error.status, error.to_dict()))
        self.assertEqual(self.provider.calls, [])

    def test_postcommit_errors_never_publish_citations_or_done(self):
        """Safe terminal errors preserve provisional answer and close the producer."""
        for deltas, error in [(['Prefix', '[[cite:99]]'], None), (['Prefix'], RuntimeError('PRIVATE')), (['Uncited'], None)]:
            self.provider = Provider(deltas, error)
            self.factory.return_value = self.provider
            response = self.request()
            wire = events(response.iter_lines())
            self.assertEqual(response.status_code, 200)
            self.assertEqual([name for name, _ in wire], ['answer', 'error'])
            self.assertNotIn('PRIVATE', response.text)
            self.assertTrue(self.provider.closed)

    def test_request_start_snapshot_survives_rename_deleting_then_new_request_excludes(self):
        """Mutate only SQLite after resolution; request uses detached names and no reread."""
        def search(question, scope, limit):
            with self.database.session() as session:
                file = session.get(File, self.file)
                assert file is not None
                file.name, file.status = 'renamed', 'deleting'
                session.commit()
            return [source(7, file_id=self.file)]

        self.search.side_effect = search
        wire = events(self.request().iter_lines())
        self.assertEqual(wire[-2][1]['citations'][0]['file_name'], 'same')
        self.resolve.assert_called_once()
        self.search.reset_mock()
        self.assertEqual(events(self.request().iter_lines())[
                         0], ('answer', {'text': FOLDER_FALLBACK}))
        self.search.assert_not_called()

    def test_real_filtered_qdrant_global_12_one_embedding(self):
        """Run real in-memory Qdrant prefilter over controlled vectors, not BGE inference."""
        embedder = Embedder()
        client = QdrantClient(':memory:', force_disable_check_same_thread=True)
        self.stack.callback(client.close)
        client.create_collection('folder', vectors_config=VectorParams(
            size=3, distance=Distance.COSINE))
        other = self.file_for(self.user.id, self.folder)
        points = []
        for index in range(15):
            file = self.file if index % 2 else other
            score = 0.2 + index * 0.03
            points.append(PointStruct(id=str(uuid4()), vector=[score, (1-score**2)**0.5, 0], payload=source(
                index, file_id=file).model_dump(mode='json', exclude={'score'})))
        points.append(PointStruct(id=str(uuid4()), vector=[1, 0, 0], payload=source(
            99, file_id=uuid4(), text='FOREIGN').model_dump(mode='json', exclude={'score'})))
        client.upsert('folder', points, wait=True)
        self.search.side_effect = retrieve_scoped
        with patch('app.pipeline.retrieval.storage', return_value=Storage(embedder, client, 'folder')), patch.object(client, 'query_points', wraps=client.query_points) as query:
            response = self.request()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(embedder.calls, [['question']])
        query.assert_called_once()
        args = query.call_args.kwargs
        self.assertEqual(args['limit'], 12)
        self.assertEqual(args['query_filter'].model_dump(exclude_none=True), {'must': [
                         {'key': 'file_id', 'match': {'any': sorted(map(str, [self.file, other]))}}]})
        self.assertEqual(len(self.provider.prepared[1]), 12)
        self.assertNotIn('FOREIGN', str(self.provider.prepared))

    def test_actual_asgi_disconnect_closes_provider(self):
        """Send a real ASGI disconnect after first SSE without persistent services."""
        async def exercise():
            sent = False
            disconnected = asyncio.Event()

            async def receive():
                nonlocal sent
                if not sent:
                    sent = True
                    return {'type': 'http.request', 'body': b'{"question":"q"}', 'more_body': False}
                await disconnected.wait()
                return {'type': 'http.disconnect'}

            async def send(message):
                if b'event: answer' in message.get('body', b''):
                    disconnected.set()
            path = f'/folders/{self.folder}/ask'
            scope = dict(type='http', asgi={'version': '3.0', 'spec_version': '2.3'}, http_version='1.1', method='POST', scheme='http', path=path, raw_path=path.encode(), query_string=b'', root_path='', headers=[
                         (b'content-type', b'application/json'), (b'authorization', self.headers['Authorization'].encode())], client=('127.0.0.1', 1234), server=('127.0.0.1', 80))
            await asyncio.wait_for(app(scope, receive, send), timeout=5)
            self.assertTrue(disconnected.is_set())

        self.provider.deltas = ['part'] * 1000
        asyncio.run(exercise())
        self.assertTrue(self.provider.closed)

    def test_shared_real_provider_preflight_precedes_http_commit_for_both_endpoints(self):
        """Run the real guard with mocked SDK counts through File and Folder routes."""
        self.factory.side_effect = GeminiFlashProvider
        with patch.dict(os.environ, {'GEMINI_API_KEY': 'test-only', 'GEMINI_MODEL': 'test-model', 'GEMINI_MAX_INPUT_TOKENS': '100'}), patch('app.pipeline.generation.gemini.genai.Client') as sdk, patch('app.routers.files.retrieve', return_value=[source(7, file_id=self.file)]):
            client = sdk.return_value.__enter__.return_value
            response = client.interactions.create.return_value
            response.__enter__.return_value = response
            response.__iter__.side_effect = lambda: iter(
                [start(), delta('Answer[[cite:0]]'), completed()])
            paths = [f'/folders/{self.folder}/ask', f'/files/{self.file}/ask']
            for path in paths:
                for count in (99, 100, 101):
                    with self.subTest(path=path, count=count):
                        client.reset_mock()
                        client.models.count_tokens.return_value.total_tokens = count
                        result = self.http.post(path, json={'question': 'q'})
                        self.assertEqual(result.status_code,
                                         413 if count > 100 else 200)
                        client.models.count_tokens.assert_called_once()
                        if count > 100:
                            client.interactions.create.assert_not_called()
                            self.assertEqual(
                                result.json()['code'], 'GENERATION_INPUT_LIMIT_EXCEEDED')
                        else:
                            self.assertEqual([name for name, _ in events(result.iter_lines())], [
                                             'answer', 'citations', 'done'])
                            self.assertEqual(
                                client.models.count_tokens.call_args.kwargs['contents'], client.interactions.create.call_args.kwargs['input'])
                client.reset_mock()
                with patch.dict(os.environ, {'GEMINI_MAX_INPUT_TOKENS': ''}):
                    client.models.count_tokens.return_value.total_tokens = 12001
                    result = self.http.post(path, json={'question': 'q'})
                self.assertEqual(result.status_code, 413)
                client.models.count_tokens.assert_called_once()
                client.interactions.create.assert_not_called()
