"""Offline membership acceptance; SQLite/compiled SQL do not prove native PG locks."""
import json
import unittest
from jwt import PyJWT
from typing import Any
from pathlib import Path
from copy import deepcopy
from httpx import Response
from fastapi import FastAPI
from uuid import UUID, uuid4
from contextlib import ExitStack
from concurrent.futures import Future
from unittest.mock import Mock, patch
from datetime import datetime, timedelta
from fastapi.testclient import TestClient

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.dialects import postgresql
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy import Engine, delete, event, select, update

from app.core.cors import configure_cors
from app.core.constants import constants

from app.pipeline import projects
from app.routers.projects import router

from app.schemas.constants import CorsConstants
from app.schemas.files.response import FileResponse
from app.schemas.folders.response import FolderResponse
from app.schemas.projects.membership import ProjectFileResponse, ProjectFolderResponse
from app.schemas.projects.listing import ProjectFileListResponse, ProjectFolderListResponse

from app.db.postgres import Database
from app.models.postgres import Base, File, Folder, ProjectFile, ProjectFolder

from app.errors.postgres import PostgresConnectionError

from tests import test_34_projects_crud as crud
from tests import project_membership_http as native


class MembershipTests(unittest.TestCase):
    """Exercise actual router/auth/transactions with only synthetic in-memory data."""

    engine: Engine
    database: Database
    client: TestClient
    owners: list[UUID]
    tokens: list[str]
    project: UUID
    other: UUID
    foreign: UUID
    file: UUID
    folder: UUID
    now: datetime

    setUp = crud.ProjectApiTests.setUp
    seed = crud.ProjectApiTests.seed
    error = crud.ProjectApiTests.error

    def call(self, method, kind="files", target=None, project=None, owner=0, **kwargs):
        """Request one typed membership route using a synthetic authenticated owner."""
        path = f"/projects/{project or self.project}/{kind}"
        if method != "GET":
            path += "/" + str(target or (self.file if kind ==
                              "files" else self.folder))
        headers = kwargs.pop(
            "headers", {"Authorization": "Bearer " + self.tokens[owner]})

        return self.client.request(method, path, headers=headers, **kwargs)

    def snapshot(self):
        """Compare every synthetic table without exposing its contents in diagnostics."""
        with self.engine.connect() as connection:
            return {name: sorted(repr(tuple(row)) for row in connection.execute(select(table)))
                    for name, table in Base.metadata.tables.items() if name in {
                        "users", "folders", "files", "projects", "project_files", "project_folders"}}

    def capture(self):
        """Compile executed statements as PostgreSQL while exercising in-memory state."""
        statements = []

        def record(connection, clause, multiparams, params, options):
            statements.append(
                str(clause.compile(dialect=postgresql.dialect())))

        event.listen(self.engine, "before_execute", record)
        self.addCleanup(event.remove, self.engine, "before_execute", record)

        return statements

    def test_exact_composed_dtos_and_openapi_bodyless_success(self):
        for model, field, canonical, envelope, key in (
            (ProjectFileResponse, "file", FileResponse,
             ProjectFileListResponse, "files"),
            (ProjectFolderResponse, "folder", FolderResponse,
             ProjectFolderListResponse, "folders"),
        ):
            self.assertEqual(set(model.model_fields), {"created_at", field})
            self.assertIs(model.model_fields[field].annotation, canonical)
            self.assertEqual(set(envelope.model_fields), {key})
            self.assertEqual(envelope(**{key: []}).model_dump(), {key: []})
        app = self.client.app
        assert isinstance(app, FastAPI)
        schema = app.openapi()
        for kind, identifier in (("files", "file_id"), ("folders", "folder_id")):
            for method, suffix in (("get", ""), ("put", f"/{{{identifier}}}"), ("delete", f"/{{{identifier}}}")):
                operation = schema["paths"][f"/projects/{{project_id}}/{kind}{suffix}"][method]
                self.assertNotIn("requestBody", operation)
                for status in (("201", "204") if method == "put" else ("204",) if method == "delete" else ()):
                    self.assertNotIn("content", operation["responses"][status])

    def test_empty_missing_foreign_and_one_statement_reads(self):
        empty = self.seed(self.owners[0])
        statements = self.capture()
        for kind, function in (("files", projects.file_listing), ("folders", projects.folder_listing)):
            for project, count in ((empty, 0), (self.project, 1)):
                statements.clear()
                result = function(self.owners[0], project).model_dump()
                self.assertEqual(len(result[kind]), count)
                self.assertEqual(len(statements), 1)
                sql = statements[0]
                self.assertEqual(sql.count("LEFT OUTER JOIN"), 2)
                self.assertIn("projects.owner_id =", sql)
                self.assertIn(
                    f"project_{kind}.owner_id = projects.owner_id", sql)
                self.assertIn(
                    f"{kind}.owner_id = project_{kind}.owner_id", sql)
                for forbidden in ("FOR UPDATE", "LIMIT", "ORDER BY"):
                    self.assertNotIn(forbidden, sql)
            missing = self.call("GET", kind, project=uuid4())
            foreign = self.call("GET", kind, project=self.foreign)
            self.error(missing, 404, "PROJECT_NOT_FOUND", "Project not found")
            self.assertEqual(missing.json(), foreign.json())

    def test_complete_direct_collections_above_one_hundred(self):
        with self.database.session() as session:
            for index in range(110):
                folder, file = uuid4(), uuid4()
                session.add(Folder(id=folder, owner_id=self.owners[0], parent_id=self.folder,
                                   name=str(index), description=None, created_at=self.now, updated_at=self.now))
                session.add(File(id=file, owner_id=self.owners[0], folder_id=folder, name=str(index), description=None,
                                 original_name="synthetic.md", extension=".md", size_bytes=1,
                                 status=("processing", "ready", "deleting")[index % 3], created_at=self.now, updated_at=self.now))
                session.add(ProjectFile(project_id=self.project, file_id=file,
                            owner_id=self.owners[0], created_at=self.now))
                session.add(ProjectFolder(project_id=self.project,
                            folder_id=folder, owner_id=self.owners[0], created_at=self.now))
            session.commit()
        statements = self.capture()
        for kind, function in (("files", projects.file_listing), ("folders", projects.folder_listing)):
            statements.clear()
            result = function(self.owners[0], self.project).model_dump()
            self.assertEqual(len(statements), 1)
            self.assertEqual(len(result[kind]), 111)
            self.assertEqual(len(self.call("GET", kind).json()[kind]), 111)
        self.assertEqual({item["file"]["status"] for item in self.call("GET").json()["files"]},
                         {"processing", "ready", "deleting"})

    def test_live_metadata_including_deleting_without_expansion(self):
        before = self.snapshot()
        with self.database.session() as session:
            session.execute(update(File).where(File.id == self.file).values(
                name="renamed file", description="current", status="deleting"))
            session.execute(update(Folder).where(Folder.id == self.folder).values(
                name="renamed folder", description="current"))
            session.commit()
        for kind, field, model in (("files", "file", FileResponse), ("folders", "folder", FolderResponse)):
            body = self.call("GET", kind).json()
            self.assertEqual(len(body[kind]), 1)
            item = body[kind][0]
            self.assertEqual(set(item), {"created_at", field})
            self.assertEqual(set(item[field]), set(model.model_fields))
            self.assertTrue(item[field]["name"].startswith("renamed"))
            self.assertEqual(item[field]["description"], "current")
        self.assertEqual(self.call("GET").json()[
                         "files"][0]["file"]["status"], "deleting")
        after = self.snapshot()
        for name in ("projects", "project_files", "project_folders"):
            self.assertEqual(before[name], after[name])

    def test_processing_ready_new_duplicate_and_root_file(self):
        for status in ("processing", "ready"):
            self.call("DELETE")
            with self.database.session() as session:
                session.execute(update(File).where(
                    File.id == self.file).values(status=status, folder_id=None))
                session.commit()
            self.assertEqual(self.call("PUT").status_code, 201)
            before = self.snapshot()
            response = self.call("PUT")
            self.assertEqual(
                (response.status_code, response.content), (204, b""))
            self.assertEqual(before, self.snapshot())

    def test_deleting_new_and_duplicate_reject_without_changes(self):
        with self.database.session() as session:
            session.execute(update(File).where(
                File.id == self.file).values(status="deleting"))
            session.commit()
        for linked in (True, False):
            if not linked:
                self.call("DELETE")
            before = self.snapshot()
            self.error(self.call("PUT"), 409, "FILE_DELETING",
                       "File is being deleted")
            self.assertEqual(before, self.snapshot())

    def test_both_types_idempotence_readd_and_timestamp_isolation(self):
        for kind in ("files", "folders"):
            before = self.snapshot()
            self.assertEqual(self.call("PUT", kind).status_code, 204)
            self.assertEqual(before, self.snapshot())
            old = self.call("GET", kind).json()[kind][0]["created_at"]
            for _ in range(2):
                response = self.call("DELETE", kind)
                self.assertEqual(
                    (response.status_code, response.content), (204, b""))
            with patch("app.pipeline.projects.datetime") as clock:
                clock.now.return_value = self.now + timedelta(hours=1)
                response = self.call("PUT", kind)
            self.assertEqual(
                (response.status_code, response.content), (201, b""))
            new = self.call("GET", kind).json()[kind][0]["created_at"]
            self.assertNotEqual(old, new)
            after = self.snapshot()
            for name in ("files", "folders", "projects", "users"):
                self.assertEqual(before[name], after[name])

    def test_nested_empty_and_overlapping_folder_attachment(self):
        nested = uuid4()
        with self.database.session() as session:
            session.add(Folder(id=nested, owner_id=self.owners[0], parent_id=self.folder, name="empty child",
                               description=None, created_at=self.now, updated_at=self.now))
            session.commit()
        self.assertEqual(self.call("PUT", "folders",
                         target=nested).status_code, 201)
        self.assertEqual(self.call("PUT", "folders",
                         target=nested).status_code, 204)
        self.assertEqual({row["folder"]["id"] for row in self.call("GET", "folders").json()["folders"]},
                         {str(nested), str(self.folder)})
        self.assertEqual(self.call("GET").json()[
                         "files"][0]["file"]["id"], str(self.file))

    def test_removal_preserves_other_project_types_sources_and_empty_project(self):
        before = self.snapshot()
        for kind in ("files", "folders"):
            self.assertEqual(self.call("DELETE", kind).status_code, 204)
            self.assertEqual(self.call("GET", kind).json(), {kind: []})
            self.assertEqual(
                len(self.call("GET", kind, project=self.other).json()[kind]), 1)
        after = self.snapshot()
        for name in ("files", "folders", "projects", "users"):
            self.assertEqual(before[name], after[name])
        self.assertEqual(self.client.get(f"/projects/{self.project}", headers={
                         "Authorization": "Bearer " + self.tokens[0]}).status_code, 200)

    def test_project_first_target_privacy_and_removal_without_target_lookup(self):
        for kind in ("files", "folders"):
            target = self.file if kind == "files" else self.folder
            before = self.snapshot()
            for project in (self.foreign, uuid4()):
                self.error(self.call("PUT", kind, project=project, target=uuid4(
                )), 404, "PROJECT_NOT_FOUND", "Project not found")
                self.error(self.call("DELETE", kind, project=project),
                           404, "PROJECT_NOT_FOUND", "Project not found")
            missing = self.call("PUT", kind, target=uuid4())
            foreign = self.call("PUT", kind, target=target,
                                owner=1, project=self.foreign)
            code, message = ("FILE_NOT_FOUND", "File not found") if kind == "files" else (
                "FOLDER_NOT_FOUND", "Folder not found")
            self.error(missing, 404, code, message)
            self.assertEqual(missing.json(), foreign.json())
            with patch("app.pipeline.projects.files.owned", side_effect=AssertionError("Unexpected target lookup")), patch(
                    "app.pipeline.projects.folders.owned", side_effect=AssertionError("Unexpected target lookup")):
                for identifier in (uuid4(), target):
                    self.assertEqual(self.call(
                        "DELETE", kind, target=identifier, owner=1, project=self.foreign).status_code, 204)
            self.assertEqual(before, self.snapshot())

    def test_all_six_authenticate_once_before_invalid_path_query_body(self):
        with self.database.session() as session:
            session.execute(delete(Base.metadata.tables["users"]).where(
                Base.metadata.tables["users"].c.id == self.owners[2]))
            session.commit()
        secret = constants.auth.AUTH_ACCESS_TOKEN_SECRET.get_secret_value()
        expired = PyJWT().encode(
            {"sub": str(self.owners[0]), "iat": 1, "exp": 2}, secret, algorithm="HS256")
        tokens = (None, "invalid", expired, self.tokens[2], self.tokens[3])
        for kind in ("files", "folders"):
            for method in ("GET", "PUT", "DELETE"):
                path = f"/projects/invalid/{kind}" + (
                    "/invalid" if method != "GET" else "") + "?owner_id=invalid"
                for token in tokens:
                    before = self.snapshot()
                    headers = {"Content-Type": "application/json"}
                    if token is not None:
                        headers["Authorization"] = "Bearer " + token
                    self.error(self.client.request(method, path, headers=headers, content=b"{"),
                               401, "INVALID_ACCESS_TOKEN", "Invalid access token")
                    self.assertEqual(before, self.snapshot())
                with patch("app.routers.projects.current", wraps=__import__("app.pipeline.auth.current", fromlist=["current"]).current) as current:
                    self.assertEqual(
                        self.call(method, kind).status_code in (200, 201, 204), True)
                    current.assert_called_once()

    def test_authenticated_path_and_query_validation_is_strict_sanitized(self):
        before = self.snapshot()
        for kind in ("files", "folders"):
            for method in ("GET", "PUT", "DELETE"):
                for path in (f"/projects/invalid/{kind}" + ("/invalid" if method != "GET" else ""),
                             f"/projects/{self.project}/{kind}" + ("/" + str(uuid4()) if method != "GET" else "") + "?owner_id=private-sentinel"):
                    response = self.client.request(
                        method, path, headers={"Authorization": "Bearer " + self.tokens[0]})
                    self.assertEqual(response.status_code, 422)
                    self.assertEqual(
                        response.json()["code"], "UNPROCESSABLE_ENTITY")
                    self.assertNotIn("private-sentinel", response.text)
        self.assertEqual(before, self.snapshot())

    def test_unsolicited_bodies_cannot_supply_authority_or_metadata(self):
        for kind in ("files", "folders"):
            for content in (b"{", b'{"owner_id":"foreign","created_at":"forged","name":"forged"}'):
                for method in ("GET", "DELETE", "PUT"):
                    response = self.call(method, kind, content=content, headers={
                        "Authorization": "Bearer " + self.tokens[0], "Content-Type": "application/json"})
                    self.assertIn(response.status_code, (200, 201, 204))
            item = self.call("GET", kind).json()[kind][0]
            self.assertEqual(
                item["file" if kind == "files" else "folder"]["name"], "source")

    def test_compiled_lock_order_conflict_returning_and_exact_scoped_delete(self):
        statements = self.capture()
        for kind, singular in (("files", "file"), ("folders", "folder")):
            statements.clear()
            self.assertEqual(self.call("PUT", kind).status_code, 204)
            queries = [sql for sql in statements if "FROM users" not in sql]
            self.assertIn("FROM projects", queries[0])
            self.assertIn("FOR UPDATE", queries[0])
            self.assertIn(f"FROM {kind}", queries[1])
            self.assertEqual("FOR UPDATE" in queries[1], kind == "files")
            self.assertIn(
                f"ON CONFLICT (project_id, {singular}_id) DO NOTHING RETURNING project_{kind}.{singular}_id", queries[2])
            statements.clear()
            self.call("DELETE", kind)
            queries = [sql for sql in statements if "FROM users" not in sql]
            self.assertEqual(len(queries), 2)
            self.assertIn("FOR UPDATE", queries[0])
            self.assertTrue(queries[1].startswith(
                f"DELETE FROM project_{kind}"))
            for field in ("project_id", f"{singular}_id", "owner_id"):
                self.assertIn(f"project_{kind}.{field} =", queries[1])

    def test_execute_and_commit_failures_rollback_without_success(self):
        for kind in ("files", "folders"):
            for method in ("PUT", "DELETE"):
                for failure in ("execute", "commit"):
                    with self.subTest(kind=kind, method=method, failure=failure):
                        self.call("DELETE", kind)
                        self.assertEqual(
                            self.call("PUT", kind).status_code, 201)
                        if method == "PUT":
                            self.call("DELETE", kind)
                        before = self.snapshot()
                        rolled = Mock()

                        class FailingSession(Session):
                            def scalar(self, statement, *args, **kwargs):
                                if failure == "execute" and statement.is_insert:
                                    raise SQLAlchemyError(
                                        "private-database-sentinel")
                                return super().scalar(statement, *args, **kwargs)

                            def execute(self, *args, **kwargs):
                                if failure == "execute":
                                    raise SQLAlchemyError(
                                        "private-database-sentinel")
                                return super().execute(*args, **kwargs)

                            def commit(self):
                                if failure == "commit":
                                    raise SQLAlchemyError(
                                        "private-database-sentinel")
                                return super().commit()

                            def rollback(self):
                                rolled()
                                return super().rollback()

                        database = Database(self.engine, sessionmaker(
                            bind=self.engine, class_=FailingSession))
                        with patch("app.pipeline.projects.postgres", return_value=database):
                            response = self.call(method, kind)
                        self.error(response, 500, "POSTGRES_OPERATION_FAILED",
                                   "Unable to complete database operation")
                        self.assertNotIn(
                            "private-database-sentinel", response.text)
                        rolled.assert_called_once()
                        self.assertEqual(before, self.snapshot())

    def test_corrupt_missing_or_foreign_resource_fails_closed(self):
        for kind, model, identifier in (("files", File, self.file), ("folders", Folder, self.folder)):
            with self.database.session() as session:
                session.execute(update(model).where(
                    model.id == identifier).values(owner_id=self.owners[1]))
                session.commit()
            self.error(self.call("GET", kind), 500, "POSTGRES_OPERATION_FAILED",
                       "Unable to complete database operation")
            with self.database.session() as session:
                session.execute(delete(model).where(model.id == identifier))
                session.commit()
            self.assertEqual(self.call("GET", kind).status_code, 500)

    def test_read_failures_and_connection_error_boundary(self):
        for kind in ("files", "folders"):
            with patch.object(Session, "execute", side_effect=SQLAlchemyError("private-sentinel")):
                with patch("app.routers.projects.current", return_value=Mock(id=self.owners[0])):
                    self.assertEqual(self.call("GET", kind).status_code, 500)
            with patch("app.pipeline.projects.postgres", side_effect=PostgresConnectionError()):
                self.assertEqual(self.call("GET", kind).status_code, 503)

    def test_memberships_never_call_storage_ingestion_deletion_or_providers(self):
        with ExitStack() as stack:
            calls = [stack.enter_context(patch(target, side_effect=AssertionError("External work forbidden"))) for target in (
                "app.pipeline.files.storage", "app.pipeline.files.delete", "app.pipeline.files.deleting", "app.pipeline.files.finish",
                "app.pipeline.upload.upload", "app.routers.files.retrieve", "app.routers.files.GeminiFlashProvider")]
            for kind in ("files", "folders"):
                for method in ("GET", "DELETE", "PUT"):
                    self.assertIn(
                        self.call(method, kind).status_code, (200, 201, 204))
            for call in calls:
                call.assert_not_called()

    def test_put_cors_allowed_denied_headers_and_authenticated_actual_request(self):
        source = self.client.app
        assert isinstance(source, FastAPI)
        app = FastAPI()
        app.include_router(router)
        app.exception_handlers.update(source.exception_handlers)
        with patch.object(constants, "cors", CorsConstants(CORS_ORIGINS=["https://atlas.example"])):
            configure_cors(app)
        with TestClient(app) as client:
            for origin in ("https://atlas.example", "https://denied.example"):
                response = client.options(f"/projects/{self.project}/files/{self.file}", headers={
                    "Origin": origin, "Access-Control-Request-Method": "PUT", "Access-Control-Request-Headers": "Authorization, Content-Type"})
                self.assertEqual(
                    response.status_code, 200 if origin == "https://atlas.example" else 400)
                self.assertEqual(response.headers.get(
                    "access-control-allow-origin"), origin if response.status_code == 200 else None)
                self.assertEqual(
                    response.headers["access-control-allow-methods"], "POST, GET, PATCH, PUT, DELETE")
                self.assertEqual(
                    response.headers["access-control-allow-credentials"], "true")
            denied = client.options("/projects", headers={"Origin": "https://atlas.example", "Access-Control-Request-Method": "PUT",
                                                          "Access-Control-Request-Headers": "X-Owner"})
            self.assertEqual(denied.status_code, 400)
            self.assertEqual(client.put(f"/projects/{self.project}/files/{self.file}", headers={
                             "Origin": "https://atlas.example"}).status_code, 401)


class NativeProbeGuardTests(unittest.TestCase):
    """Exercise helper guards without opening PostgreSQL or HTTP connections."""

    def test_invalid_target_or_unledgered_fixture_never_connects(self):
        engine = Mock()
        database = "atlas_projects_verify_" + uuid4().hex
        owner, project, resource = uuid4(), uuid4(), uuid4()
        ledger = {"database": database, "origin": "http://127.0.0.1:18003", "owners": [str(owner)],
                  "projects": [str(project)], "files": [str(resource)]}
        for origin, target, records in (("https://remote.example", database, ledger),
                                        (ledger["origin"],
                                         constants.postgres.POSTGRES_DB, ledger),
                                        (ledger["origin"], database, {}),
                                        ("http://127.0.0.1:18003/?token=forbidden", database, ledger)):
            with self.assertRaises(ValueError):
                native.guard(engine, origin, target, owner,
                             project, resource, "files", records)
            engine.connect.assert_not_called()

    def test_native_database_identity_must_match_before_any_http(self):
        engine = Mock()
        database = "atlas_projects_verify_" + uuid4().hex
        owner, project, resource = uuid4(), uuid4(), uuid4()
        ledger = {"database": database, "origin": "http://127.0.0.1:18003", "owners": [str(owner)],
                  "projects": [str(project)], "files": [str(resource)]}
        engine.connect.return_value.__enter__ = Mock(return_value=Mock())
        engine.connect.return_value.__exit__ = Mock(return_value=False)
        with patch.object(native, "request") as request, self.assertRaises(ValueError):
            native.duplicates(engine, ledger["origin"], "synthetic",
                              database, owner, project, resource, "files", ledger, Mock())
        request.assert_not_called()

    def test_missing_observed_lock_cannot_pass_elapsed_time(self):
        observer, future = Mock(), Mock()
        observer.execute.return_value.mappings.return_value.all.return_value = []
        future.done.return_value = True
        with self.assertRaises(AssertionError):
            native.waiting(observer, 123, future)

    def graph(self, ordered=True) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
        start = '2026-12-09 14:00:00+00:00'
        target = dict(pid=1, backend_start=start, xid='42', table='projects', relation=99,
                      page=0, tuple=1, submitted=start, delete_submitted=start)
        root = dict(pid=1, backend_start=start, backend_xid='42',
                    state='idle in transaction', blockers=[])
        put = dict(pid=2, backend_start=start, xact_start=start, query_start=start, state='active',
                   wait_event_type='Lock', query='SELECT projects.id FROM projects WHERE id=$1 AND owner_id=$2 FOR UPDATE', blockers=[1])
        remove = dict(put, pid=3, blockers=[2])

        def lock(pid, kind, granted, mode, **fields):
            return dict(pid=pid, locktype=kind, granted=granted, mode=mode, relation=99,
                        page=0, tuple=1, transactionid='42', **fields)
        locks = [lock(1, 'transactionid', True, 'ExclusiveLock'), lock(2, 'tuple', True, 'AccessExclusiveLock'),
                 lock(2, 'transactionid', False, 'ShareLock')]
        if ordered:
            locks.append(lock(3, 'tuple', False, 'AccessExclusiveLock'))
        return dict(sessions=[root, put, remove] if ordered else [root, put], locks=locks), target, put

    def test_direct_wait_requires_exact_row_and_transaction(self):
        view, target, put = self.graph(False)
        self.assertEqual(native.observed(view, target), put)

    def test_snapshot_explicitly_produces_numeric_relation_oids(self):
        observer = Mock()
        native.snapshot(observer)
        statement = str(observer.execute.call_args.args[0])
        self.assertIn('relation::bigint AS relation', statement)
        self.assertIn('transactionid::text', statement)
        self.assertIn('pg_blocking_pids(pid) AS blockers', statement)
        observer.rollback.assert_called_once_with()

    def test_retained_oid_json_failure_and_exact_numeric_contract(self):
        fixture = json.loads((Path(__file__).parent / 'fixtures' /
                             'project_membership_oid_observation.json').read_text())
        view, target = fixture['snapshot'], fixture['target']
        self.assertIs(type(target['relation']), int)
        self.assertTrue(
            any(type(row['relation']) is str for row in view['locks']))
        with self.assertRaisesRegex(AssertionError, 'exact ledgered row/transaction'):
            native.observed(view, target)
        numeric = deepcopy(view)
        for row in numeric['locks']:
            if row['relation'] is not None:
                self.assertIs(type(row['relation']), str)
                self.assertTrue(row['relation'].isdecimal())
                row['relation'] = int(row['relation'])
        result = native.observed(numeric, target)
        assert result is not None
        self.assertEqual(result['pid'], 268)
        for row in numeric['locks']:
            if row['locktype'] == 'tuple':
                row['relation'] += 1
        with self.assertRaisesRegex(AssertionError, 'exact ledgered row/transaction'):
            native.observed(numeric, target)

    def test_native_scalar_mismatches_do_not_coerce_into_identity(self):
        for field, value in (('relation', '99'), ('page', '0'), ('tuple', '1'),
                             ('transactionid', 42), ('granted', 'true')):
            view, target, _ = self.graph(False)
            for row in view['locks']:
                if field in {'relation', 'page', 'tuple'} and row['locktype'] == 'tuple' or (
                        field in {'transactionid', 'granted'} and row['locktype'] == 'transactionid'):
                    row[field] = value
            with self.subTest(field=field), self.assertRaises(AssertionError):
                native.observed(view, target)

    def test_exact_ordered_chain_is_observed(self):
        view, target, put = self.graph()
        result = native.observed(view, target, put)
        assert result is not None
        self.assertEqual(result['pid'], 3)

    def test_unrelated_additional_incomplete_and_direct_delete_edges_reject(self):
        for blockers in ([9], [1], [], [2, 9], [1, 2]):
            with self.subTest(blockers=blockers):
                view, target, put = self.graph()
                view['sessions'][2]['blockers'] = blockers
                with self.assertRaises(AssertionError):
                    native.observed(view, target, put)

    def test_ambiguous_worker_identity_rejects(self):
        view, target, put = self.graph()
        view['sessions'].append(dict(view['sessions'][2], pid=4))
        with self.assertRaises(AssertionError):
            native.observed(view, target, put)

    def test_changed_or_completed_blocker_rejects(self):
        for key, value in (('backend_start', 'other'), ('backend_xid', None), ('backend_xid', '43'),
                           ('state', 'idle'), ('blockers', [9])):
            with self.subTest(key=key, value=value):
                view, target, put = self.graph()
                view['sessions'][0][key] = value
                with self.assertRaises(AssertionError):
                    native.observed(view, target, put)

    def test_changed_put_backend_transaction_query_and_edge_reject(self):
        for key, value in (('backend_start', 'other'), ('xact_start', 'other'), ('query_start', 'other'),
                           ('state', 'idle'), ('blockers', [9]), ('query', 'SELECT 1')):
            with self.subTest(key=key):
                view, target, put = self.graph()
                first = deepcopy(put)
                put[key] = value
                with self.assertRaises(AssertionError):
                    native.observed(view, target, first)

    def test_missing_or_wrong_native_lock_evidence_rejects(self):
        for index in range(4):
            view, target, put = self.graph()
            del view['locks'][index]
            with self.subTest(index=index), self.assertRaises(AssertionError):
                native.observed(view, target, put)
        for key, value in (('relation', 98), ('page', 1), ('tuple', 2), ('mode', 'RowShareLock'), ('granted', True)):
            view, target, put = self.graph()
            view['locks'][3][key] = value
            with self.subTest(key=key), self.assertRaises(AssertionError):
                native.observed(view, target, put)

    def test_delete_query_before_dispatch_rejects(self):
        view, target, put = self.graph()
        target['delete_submitted'] = '2026-12-09 14:00:01+00:00'
        with self.assertRaises(AssertionError):
            native.observed(view, target, put)

    def test_no_candidate_never_substitutes_an_unrelated_query(self):
        view, target, put = self.graph()
        view['sessions'][2]['query'] = 'SELECT folders.id FROM folders FOR UPDATE'
        self.assertIsNone(native.observed(view, target, put))

    def test_either_completed_http_worker_rejects_before_observation(self):
        for index in range(2):
            futures: list[Future[Response]] = [Future(), Future()]
            futures[index].set_result(Response(204))
            with patch.object(native, 'snapshot') as capture, self.assertRaises(AssertionError):
                native.waiting(
                    Mock(), 1, futures[1], target={}, pending=futures)
            capture.assert_not_called()

    def test_completion_during_observation_rejects(self):
        view, target, put = self.graph()
        future = Mock()
        future.done.side_effect = [False, False, True]
        checkpoint = Mock()
        with patch.object(native, 'snapshot', return_value=view), self.assertRaises(AssertionError):
            native.waiting(Mock(), 1, future, target=target,
                           first=put, checkpoint=checkpoint)
        self.assertEqual(
            checkpoint.call_args.args[0]['event'], 'native_lock_snapshot')

    def test_absent_wait_fails_at_original_ten_second_deadline(self):
        view, target, put = self.graph()
        view['sessions'].remove(view['sessions'][2])
        future = Mock()
        future.done.return_value = False
        with patch.object(native, 'snapshot', return_value=view), patch.object(native, 'sleep') as sleep, (
                patch.object(native, 'monotonic', side_effect=[100, 100, 110])):
            with self.assertRaisesRegex(AssertionError, 'Required native lock wait was not observed'):
                native.waiting(Mock(), 1, future, target=target, first=put)
        sleep.assert_called_once_with(.05)

    def test_failed_observation_and_premature_completion_release_before_join(self):
        for failure in (True, False):
            with self.subTest(observation_failure=failure):
                engine, blocker, observer, workers = Mock(), Mock(), Mock(), Mock()
                for connection in (blocker, observer):
                    connection.__enter__ = Mock(return_value=connection)
                    connection.__exit__ = Mock(return_value=False)
                engine.connect.side_effect = [blocker, observer]
                transaction = blocker.begin.return_value
                transaction.is_active = True
                order = []
                transaction.rollback.side_effect = lambda: order.append(
                    'rollback')
                workers.shutdown.side_effect = lambda **kwargs: order.append(
                    'join')
                workers.submit.return_value.done.return_value = True
                response = Mock()
                response.mappings.return_value.one.return_value = dict(
                    pid=1, backend_start='start', xid='42')
                location = Mock()
                location.mappings.return_value.one.return_value = dict(
                    relation=99, location='(0,1)', xmax='42')
                blocker.execute.side_effect = [Mock(), response, location]
                blocker.scalar.return_value = '2026-12-09 14:00:00+00:00'
                first = dict(pid=2, query='SELECT id FROM projects FOR UPDATE')
                with patch.object(native, 'guard'), patch.object(native, 'state', return_value=[]), (
                        patch.object(native, 'snapshot', return_value={'sessions': []})), (
                        patch.object(native, 'ThreadPoolExecutor', return_value=workers)), (
                        patch.object(native, 'waiting', side_effect=AssertionError('missing wait') if failure else None,
                                     return_value=first)), self.assertRaises(AssertionError):
                    native.serialization(engine, 'http://127.0.0.1:18003', 'synthetic', 'isolated', uuid4(),
                                         uuid4(), uuid4(), 'folders', {}, Mock())
                transaction.commit.assert_not_called()
                self.assertEqual(order, ['rollback', 'join'])


if __name__ == "__main__":
    unittest.main()
