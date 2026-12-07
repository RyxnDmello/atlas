"""Local Project contracts; SQLite and compiled SQL do not prove native PG locking/cascades."""
import os
import unittest
from jwt import PyJWT
from fastapi import FastAPI
from uuid import UUID, uuid4
from contextlib import ExitStack
from pydantic import ValidationError
from unittest.mock import Mock, patch
from fastapi.testclient import TestClient
from datetime import datetime, timedelta, timezone

from sqlalchemy.pool import StaticPool
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.dialects import postgresql
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy import create_engine, event, select

from app.db.postgres import Database
from app.core.constants import constants

from app.pipeline import projects
from app.pipeline.auth.access import Access
from app.pipeline.auth.current import current

from app.routers.projects import router

from app.schemas.projects.query import ProjectQuery
from app.schemas.projects.response import ProjectResponse
from app.schemas.projects.listing import ProjectListResponse
from app.schemas.projects.requests import ProjectCreate, ProjectPatch

from app.models.postgres.base import Base
from app.models.postgres import File, Folder, Project, ProjectFile, ProjectFolder, User

from app.errors.api import ApiError
from app.errors.handlers import cast_handle_api_error
from app.errors.postgres import PostgresConnectionError, PostgresOperationError


KEYS = {"id", "name", "description", "created_at", "updated_at"}


class ProjectSchemaTests(unittest.TestCase):
    """Exercise omission, null, normalization and strict metadata boundaries."""

    def test_create_normalizes_name_and_description(self):
        for value, expected in ((None, None), (" \n ", None), ("  details  ", "details")):
            request = ProjectCreate(name="  Same  ", description=value)
            self.assertEqual(request.name, "Same")
            self.assertEqual(request.description, expected)
        self.assertIsNone(ProjectCreate(name="same").description)

    def test_patch_preserves_omission_and_allows_description_clear(self):
        request = ProjectPatch(name="  Same ")
        self.assertEqual(request.name, "Same")
        self.assertEqual(request.model_fields_set, {"name"})
        for value in (None, "", "  "):
            request = ProjectPatch(description=value)
            self.assertEqual(request.model_fields_set, {"description"})
            self.assertIsNone(request.description)
        self.assertEqual(ProjectPatch(
            description=" text ").description, "text")

    def test_invalid_names_and_descriptions(self):
        for schema in (ProjectCreate, ProjectPatch):
            for value in (None, "", " \n ", 1, True, [], {}):
                with self.subTest(schema=schema.__name__, name=value), self.assertRaises(ValidationError):
                    schema.model_validate({"name": value})
            for value in (1, False, [], {}):
                with self.subTest(schema=schema.__name__, description=value), self.assertRaises(ValidationError):
                    schema.model_validate(
                        {"name": "valid", "description": value})
        for schema in (ProjectCreate, ProjectPatch):
            with self.assertRaises(ValidationError):
                schema.model_validate({})

    def test_unknown_metadata_is_forbidden(self):
        for schema in (ProjectCreate, ProjectPatch):
            for field in ("id", "owner_id", "created_at", "updated_at", "parent_id", "folder_id",
                          "project_id", "files", "folders", "file_ids", "folder_ids", "memberships"):
                with self.subTest(schema=schema.__name__, field=field), self.assertRaises(ValidationError):
                    schema.model_validate(
                        {"name": "valid", field: str(uuid4())})

    def test_query_has_no_supported_selectors(self):
        self.assertEqual(ProjectQuery().model_dump(), {})
        for field in ("owner_id", "limit", "offset", "sort", "name", "file_id", "folder_id"):
            with self.assertRaises(ValidationError):
                ProjectQuery.model_validate({field: "untrusted"})

    def test_metadata_has_no_unapproved_maximum(self):
        value = "a" * 10001
        for schema in (ProjectCreate, ProjectPatch):
            self.assertEqual(schema(name=value, description=value).name, value)

    def test_exact_response_schema_and_safe_validation_errors(self):
        now = datetime.now(timezone.utc)
        project = Project(id=uuid4(), owner_id=uuid4(), name="same", description=None,
                          created_at=now, updated_at=now)
        result = ProjectResponse.model_validate(project)
        self.assertEqual(set(result.model_dump()), KEYS)
        self.assertEqual(ProjectListResponse(
            projects=[]).model_dump(), {"projects": []})
        for schema in (ProjectCreate, ProjectPatch, ProjectQuery):
            with self.assertRaises(ValidationError) as caught:
                schema.model_validate({"secret": "synthetic-sensitive-input"})
            self.assertNotIn("synthetic-sensitive-input",
                             str(caught.exception))
            self.assertTrue(schema.model_config.get("hide_input_in_errors"))


class ProjectApiTests(unittest.TestCase):
    """Exercise actual auth, SQLAlchemy predicates, transactions and HTTP without lifespan."""

    def setUp(self):
        scope = patch.dict(os.environ, {
                           "AUTH_ACCESS_TOKEN_SECRET": "fake-project-test-signing-secret-at-least-32-bytes"})
        scope.start()
        self.addCleanup(scope.stop)
        self.engine = create_engine("sqlite://", poolclass=StaticPool,
                                    connect_args={"check_same_thread": False}, hide_parameters=True)
        self.addCleanup(self.engine.dispose)
        for name in ("users", "folders", "files", "projects", "project_files", "project_folders"):
            Base.metadata.tables[name].create(self.engine)
        self.database = Database(self.engine, sessionmaker(bind=self.engine))
        for target in ("app.pipeline.projects.postgres", "app.pipeline.auth.current.postgres"):
            scope = patch(target, return_value=self.database)
            scope.start()
            self.addCleanup(scope.stop)
        self.now = datetime.now(timezone.utc) - timedelta(days=1)
        self.owners = [uuid4() for _ in range(4)]
        self.tokens = [Access().issue(owner) for owner in self.owners]
        with self.database.session() as session:
            for index, owner in enumerate(self.owners):
                session.add(User(id=owner, name="Synthetic", email=f"{owner}@example.invalid",
                                 password="synthetic-placeholder", verified_at=None if index == 3 else self.now,
                                 created_at=self.now, updated_at=self.now))
            session.commit()
        self.project = self.seed(self.owners[0])
        self.other = self.seed(self.owners[0])
        self.foreign = self.seed(self.owners[1])
        self.file, self.folder = uuid4(), uuid4()
        with self.database.session() as session:
            session.add(Folder(id=self.folder, owner_id=self.owners[0], parent_id=None,
                               name="source", description=None, created_at=self.now, updated_at=self.now))
            session.add(File(id=self.file, owner_id=self.owners[0], folder_id=self.folder, name="source",
                             description=None, original_name="synthetic.md", extension=".md", size_bytes=12,
                             status="ready", created_at=self.now, updated_at=self.now))
            session.flush()
            for project in (self.project, self.other):
                session.add(ProjectFile(project_id=project, file_id=self.file,
                            owner_id=self.owners[0], created_at=self.now))
                session.add(ProjectFolder(project_id=project, folder_id=self.folder,
                            owner_id=self.owners[0], created_at=self.now))
            session.commit()
        app = FastAPI()
        app.include_router(router)
        app.add_exception_handler(ApiError, cast_handle_api_error())
        self.client = TestClient(app)
        self.client.__enter__()
        self.addCleanup(self.client.__exit__, None, None, None)

    def seed(self, owner):
        identifier = uuid4()
        with self.database.session() as session:
            session.add(Project(id=identifier, owner_id=owner, name="same", description="original",
                                created_at=self.now, updated_at=self.now))
            session.commit()

        return identifier

    def request(self, method, path="/projects", owner=0, **kwargs):
        return self.client.request(method, path, headers={"Authorization": "Bearer " + self.tokens[owner]}, **kwargs)

    def snapshot(self):
        with self.engine.connect() as connection:
            return {name: sorted([tuple(row) for row in connection.execute(select(Base.metadata.tables[name]))], key=repr)
                    for name in ("projects", "project_files", "project_folders", "files", "folders")}

    def error(self, response, status, code, message):
        self.assertEqual(response.status_code, status, response.text)
        self.assertEqual(response.json(), {"error": message, "code": code})

    def test_creation_owns_identity_timestamps_and_duplicate_names(self):
        identifiers = set()
        for _ in range(2):
            response = self.request(
                "POST", json={"name": " same ", "description": "  "})
            self.assertEqual(response.status_code, 201)
            body = response.json()
            self.assertEqual(set(body), KEYS)
            self.assertEqual(body["name"], "same")
            self.assertIsNone(body["description"])
            self.assertEqual(body["created_at"], body["updated_at"])
            identifier = UUID(body["id"])
            self.assertEqual(identifier.version, 4)
            self.assertEqual(datetime.fromisoformat(
                body["created_at"]).utcoffset(), timedelta(0))
            with self.database.session() as session:
                stored = session.get(Project, identifier)
                self.assertIsNotNone(stored)
                assert stored is not None
                self.assertEqual(stored.owner_id, self.owners[0])
            identifiers.add(identifier)
        self.assertEqual(len(identifiers), 2)

    def test_collection_is_complete_owner_scoped_and_empty(self):
        for _ in range(103):
            self.seed(self.owners[0])
        for owner, expected in ((0, 105), (1, 1), (2, 0)):
            response = self.request("GET", owner=owner)
            self.assertEqual(response.status_code, 200)
            self.assertEqual(set(response.json()), {"projects"})
            self.assertEqual(len(response.json()["projects"]), expected)
            for item in response.json()["projects"]:
                self.assertEqual(set(item), KEYS)
        self.assertEqual(self.request("GET", owner=2).json(), {"projects": []})

    def test_detail_is_exact_metadata_only(self):
        response = self.request("GET", f"/projects/{self.project}")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(set(response.json()), KEYS)
        self.assertEqual(response.json()["id"], str(self.project))
        self.assertEqual(response.json()["description"], "original")

    def test_foreign_and_missing_are_identical_for_detail_patch_delete(self):
        before = self.snapshot()
        for method in ("GET", "PATCH", "DELETE"):
            results = []
            for identifier in (self.foreign, uuid4()):
                body = {"name": "untrusted"} if method == "PATCH" else None
                response = self.request(
                    method, f"/projects/{identifier}", json=body)
                self.error(response, 404, "PROJECT_NOT_FOUND",
                           "Project not found")
                results.append(response.content)
            self.assertEqual(*results)
        self.assertEqual(self.snapshot(), before)

    def test_patch_preserves_immutable_fields_sources_and_memberships(self):
        before = self.snapshot()
        stamp = self.now + timedelta(hours=1)
        with patch("app.pipeline.projects.datetime") as clock:
            clock.now.return_value = stamp
            response = self.request(
                "PATCH", f"/projects/{self.project}", json={"name": " renamed "})
            clock.now.assert_called_once_with(timezone.utc)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["name"], "renamed")
        self.assertEqual(response.json()["description"], "original")
        self.assertEqual(datetime.fromisoformat(
            response.json()["updated_at"]), stamp)
        after = self.snapshot()
        for name in ("project_files", "project_folders", "files", "folders"):
            self.assertEqual(after[name], before[name])
        with self.database.session() as session:
            stored = session.get(Project, self.project)
            assert stored is not None
            self.assertEqual(stored.owner_id, self.owners[0])
            self.assertEqual(stored.created_at.replace(
                tzinfo=timezone.utc), self.now)
        for value in (None, "", "  "):
            result = self.request(
                "PATCH", f"/projects/{self.project}", json={"description": value})
            self.assertEqual(result.status_code, 200)
            self.assertIsNone(result.json()["description"])
            self.assertEqual(result.json()["name"], "renamed")
        result = self.request(
            "PATCH", f"/projects/{self.project}", json={"name": "both", "description": " details "})
        self.assertEqual(result.json()["description"], "details")

    def test_same_value_patch_still_advances_timestamp(self):
        stamp = self.now + timedelta(hours=2)
        with patch("app.pipeline.projects.datetime") as clock:
            clock.now.return_value = stamp
            result = self.request(
                "PATCH", f"/projects/{self.project}", json={"name": "same"})
        self.assertEqual(result.status_code, 200)
        self.assertEqual(datetime.fromisoformat(
            result.json()["updated_at"]), stamp)

    def test_delete_is_hard_committed_empty_and_repeat_not_found(self):
        before = self.snapshot()
        response = self.request("DELETE", f"/projects/{self.project}", json={
                                "id": str(self.foreign), "owner_id": str(self.owners[1])})
        self.assertEqual(response.status_code, 204)
        self.assertEqual(response.content, b"")
        with self.database.session() as session:
            self.assertIsNone(session.get(Project, self.project))
            self.assertIsNotNone(session.get(Project, self.other))
            self.assertIsNotNone(session.get(Project, self.foreign))
        after = self.snapshot()
        self.assertEqual(before["files"], after["files"])
        self.assertEqual(before["folders"], after["folders"])
        self.error(self.request(
            "DELETE", f"/projects/{self.project}"), 404, "PROJECT_NOT_FOUND", "Project not found")

    def test_ignored_read_body_cannot_select_identity_or_owner(self):
        response = self.request("GET", f"/projects/{self.project}", json={
                                "id": str(self.foreign), "owner_id": str(self.owners[1])})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["id"], str(self.project))

    def test_authenticated_query_and_path_validation_is_sanitized(self):
        before = self.snapshot()
        for method, path, body in (("POST", "/projects", {"name": "valid"}), ("GET", "/projects", None),
                                   ("GET", f"/projects/{self.project}", None),
                                   ("PATCH",
                                    f"/projects/{self.project}", {"name": "valid"}),
                                   ("DELETE", f"/projects/{self.project}", None)):
            for key in ("owner_id", "limit", "sort", "folder_id"):
                self.error(self.request(method, path + "?" + key + "=synthetic-sensitive-input", json=body),
                           422, "UNPROCESSABLE_ENTITY", "Invalid request input")
            if path != "/projects":
                self.error(self.request(method, "/projects/not-a-uuid", json=body),
                           422, "UNPROCESSABLE_ENTITY", "Invalid request input")
        self.assertEqual(self.snapshot(), before)

    def test_authenticated_invalid_bodies_cannot_mutate(self):
        before = self.snapshot()
        for method, path in (("POST", "/projects"), ("PATCH", f"/projects/{self.project}")):
            for body in ({}, {"name": None}, {"name": " "}, {"name": 12}, {"name": "valid", "description": []},
                         {"name": "valid", "owner_id": str(self.owners[1])}, [], "string", None):
                self.error(self.request(method, path, json=body), 422,
                           "UNPROCESSABLE_ENTITY", "Invalid request input")
            self.error(self.client.request(method, path, headers={"Authorization": "Bearer " + self.tokens[0], "Content-Type": "application/json"}, content=b'{"name":'),
                       422, "UNPROCESSABLE_ENTITY", "Invalid request input")
        self.assertEqual(self.snapshot(), before)

    def test_all_routes_authenticate_before_invalid_input_without_mutation(self):
        before = self.snapshot()
        issued = datetime.now(timezone.utc) - timedelta(hours=2)
        expired = PyJWT().encode({"sub": str(self.owners[0]), "type": "access", "iat": issued,
                                  "exp": issued + timedelta(seconds=1), "jti": str(uuid4())},
                                 constants.auth.AUTH_ACCESS_TOKEN_SECRET.get_secret_value(), algorithm="HS256")
        credentials = ({}, {"Authorization": "Bearer invalid"}, {"Authorization": "Bearer " + expired},
                       {"Authorization": "Bearer " + Access().issue(uuid4())},
                       {"Authorization": "Bearer " + self.tokens[3]})
        for method, path in (("POST", "/projects"), ("GET", "/projects"),
                             ("GET", "/projects/not-a-uuid"), ("PATCH",
                                                               "/projects/not-a-uuid"),
                             ("DELETE", "/projects/not-a-uuid")):
            for headers in credentials:
                for invalid in ("query", "json", "both"):
                    target = path + \
                        ("?owner_id=untrusted" if invalid != "json" else "")
                    content = b'{"name":' if invalid != "query" else b'{"name":"valid"}'
                    with self.subTest(method=method, credential=list(headers.values()), invalid=invalid):
                        response = self.client.request(method, target, headers={
                                                       **headers, "Content-Type": "application/json"}, content=content)
                        self.error(
                            response, 401, "INVALID_ACCESS_TOKEN", "Invalid access token")
        self.assertEqual(self.snapshot(), before)

    def test_each_route_resolves_current_user_exactly_once(self):
        for method, path, body in (("GET", "/projects", None), ("GET", f"/projects/{self.project}", None),
                                   ("PATCH",
                                    f"/projects/{self.project}", {"name": "same"}),
                                   ("POST", "/projects", {"name": "same"}), ("DELETE", f"/projects/{self.project}", None)):
            with patch("app.routers.projects.current", wraps=current) as authenticate:
                response = self.request(method, path, json=body)
                self.assertIn(response.status_code, (200, 201, 204))
                authenticate.assert_called_once()

    def test_mutation_queries_lock_and_reads_have_no_lock_order_join_or_limit(self):
        statements = []
        original = Session.scalar
        original_scalars = Session.scalars

        def scalar(session, statement, *args, **kwargs):
            statements.append(statement)
            return original(session, statement, *args, **kwargs)

        def scalars(session, statement, *args, **kwargs):
            statements.append(statement)
            return original_scalars(session, statement, *args, **kwargs)

        for method, path, body, locked in (("GET", "/projects", None, False),
                                           ("GET",
                                            f"/projects/{self.project}", None, False),
                                           ("PATCH", f"/projects/{self.project}",
                                            {"name": "same"}, True),
                                           ("DELETE", f"/projects/{self.project}", None, True)):
            statements.clear()
            with patch.object(Session, "scalar", scalar), patch.object(Session, "scalars", scalars):
                response = self.request(method, path, json=body)
            self.assertIn(response.status_code, (200, 204))
            compiled = [statement.compile(dialect=postgresql.dialect()) for statement in statements
                        if "FROM projects" in str(statement)]
            self.assertEqual(len(compiled), 1)
            sql = str(compiled[0])
            self.assertEqual("FOR UPDATE" in sql, locked)
            self.assertIn("projects.owner_id =", sql)
            self.assertIn(self.owners[0], compiled[0].params.values())
            if path != "/projects":
                self.assertIn("projects.id =", sql)
                self.assertIn(self.project, compiled[0].params.values())
            for clause in ("ORDER BY", "LIMIT", "OFFSET", " JOIN "):
                self.assertNotIn(clause, sql)

    def test_flush_and_commit_failures_rollback_without_success(self):
        before = self.snapshot()
        for method, path, body in (("POST", "/projects", {"name": "new"}),
                                   ("PATCH",
                                    f"/projects/{self.project}", {"name": "changed"}),
                                   ("DELETE", f"/projects/{self.project}", None)):
            for failure in ("flush", "commit"):
                rolled_back = Mock()

                class FailingSession(Session):
                    def flush(self, objects=None):
                        if failure == "flush" and (self.new or self.dirty or self.deleted):
                            raise SQLAlchemyError(
                                "synthetic-sensitive-driver-diagnostic")
                        return super().flush(objects)

                    def commit(self):
                        if failure == "commit":
                            super().flush()
                            raise SQLAlchemyError(
                                "synthetic-sensitive-driver-diagnostic")
                        return super().commit()

                    def rollback(self):
                        rolled_back()
                        return super().rollback()

                database = Database(self.engine, sessionmaker(
                    bind=self.engine, class_=FailingSession))
                with self.subTest(method=method, failure=failure), patch("app.pipeline.projects.postgres", return_value=database):
                    response = self.request(method, path, json=body)
                self.error(response, 500, "POSTGRES_OPERATION_FAILED",
                           "Unable to complete database operation")
                rolled_back.assert_called_once()
                self.assertEqual(self.snapshot(), before)

    def test_read_operation_failures_and_existing_connection_boundary(self):
        for action in (lambda: projects.listing(self.owners[0]), lambda: projects.read(self.owners[0], self.project)):
            with patch("app.pipeline.projects.postgres", side_effect=SQLAlchemyError("synthetic-sensitive-driver-diagnostic")):
                with self.assertRaises(PostgresOperationError) as caught:
                    action()
                self.assertNotIn("synthetic-sensitive",
                                 caught.exception.message)
        with patch("app.pipeline.projects.postgres", side_effect=PostgresConnectionError()):
            response = self.request("GET")
        self.error(response, 503, "POSTGRES_CONNECTION_FAILED",
                   "Unable to connect to PostgreSQL")

    def test_crud_never_calls_ingestion_storage_or_providers(self):
        targets = ("app.pipeline.upload.upload", "app.pipeline.files.delete", "app.pipeline.storage.Storage",
                   "app.pipeline.retrieval.retrieve", "app.pipeline.retrieval.retrieve_scoped",
                   "app.pipeline.retrieval._embed", "app.pipeline.generation.gemini.GeminiFlashProvider",
                   "app.core.runtime.storage")
        with ExitStack() as stack:
            calls = [stack.enter_context(patch(target, side_effect=AssertionError(
                "Project CRUD crossed external boundary"))) for target in targets]
            result = self.request("POST", json={"name": "metadata"})
            self.assertEqual(result.status_code, 201)
            identifier = result.json()["id"]
            for method, path, body in (("GET", "/projects", None), ("GET", f"/projects/{identifier}", None),
                                       ("PATCH",
                                        f"/projects/{identifier}", {"description": None}),
                                       ("DELETE", f"/projects/{identifier}", None)):
                self.assertIn(self.request(
                    method, path, json=body).status_code, (200, 204))
            for call in calls:
                call.assert_not_called()

    def test_sql_delete_targets_only_project_without_manual_membership_cleanup(self):
        statements = []

        def capture(connection, cursor, statement, parameters, context, executemany):
            statements.append(statement)

        event.listen(self.engine, "before_cursor_execute", capture)
        try:
            result = self.request("DELETE", f"/projects/{self.project}")
        finally:
            event.remove(self.engine, "before_cursor_execute", capture)
        self.assertEqual(result.status_code, 204)
        deletions = [
            sql for sql in statements if sql.lstrip().upper().startswith("DELETE")]
        self.assertEqual(len(deletions), 1)
        self.assertTrue(deletions[0].startswith("DELETE FROM projects "))
