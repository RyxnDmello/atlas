"""AM05 deterministic integration: real local transactions, no native-store claims."""
import unittest
from typing import Any
from uuid import UUID, uuid4
from unittest.mock import patch
from contextlib import ExitStack, contextmanager
from datetime import datetime, timedelta, timezone

from fastapi import FastAPI
from fastapi.testclient import TestClient

from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import delete, event, select

from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, PointStruct, VectorParams

from app.pipeline.storage import Storage
from app.pipeline import files, folders, projects, upload

from app.models.postgres import File, Folder, Project, ProjectFile, ProjectFolder, User

from app.errors.api import ApiError
from app.errors.qdrant import QdrantConnectionError
from app.errors.handlers import cast_handle_api_error

from app.routers.files import router as file_router
from app.routers.projects import router as project_router

from tests.uploads import environment
from tests.test_05_upload_storage import Provider
from tests.project_lifecycle_native import upload_faults


class LifecycleTests(unittest.TestCase):
    """Compose upload/deletion with real FK cascades in isolated SQLite/Qdrant memory."""

    def setUp(self):
        self.scope = ExitStack()
        self.addCleanup(self.scope.close)
        self.database, self.user, self.headers = self.scope.enter_context(
            environment())
        for name in ("projects", "folders"):
            self.scope.enter_context(
                patch(f"app.pipeline.{name}.postgres", return_value=self.database))
        self.depth = 0
        original = self.database.session

        @contextmanager
        def session():
            self.depth += 1
            try:
                with original() as value:
                    yield value
            finally:
                self.depth -= 1

        self.scope.enter_context(patch.object(
            self.database, "session", side_effect=session))
        self.qdrant = QdrantClient(
            ":memory:", force_disable_check_same_thread=True)
        self.scope.callback(self.qdrant.close)
        self.qdrant.create_collection(
            "am05", vectors_config=VectorParams(size=3, distance=Distance.COSINE))
        self.storage = Storage(Provider(), self.qdrant, "am05")
        for name in ("files", "upload"):
            self.scope.enter_context(
                patch(f"app.pipeline.{name}.storage", return_value=self.storage))
        self.ingestion = self.scope.enter_context(
            patch("app.pipeline.upload.ingest", side_effect=self.ingest))
        app = FastAPI()
        app.include_router(file_router)
        app.include_router(project_router)
        app.add_exception_handler(ApiError, cast_handle_api_error())
        self.client = self.scope.enter_context(TestClient(app))
        self.now = datetime.now(timezone.utc) - timedelta(days=1)
        self.projects = [uuid4(), uuid4()]
        self.folder = uuid4()
        with self.database.session() as value:
            value.add_all([Project(id=p, owner_id=self.user.id, name="synthetic", description=None,
                                   created_at=self.now, updated_at=self.now) for p in self.projects])
            value.add(Folder(id=self.folder, owner_id=self.user.id, name="synthetic", description=None,
                             created_at=self.now, updated_at=self.now))
            value.flush()
            for p in self.projects:
                value.add(ProjectFolder(project_id=p, folder_id=self.folder,
                          owner_id=self.user.id, created_at=self.now))
            value.commit()
        self.target = self.seed("ready", self.folder)
        self.sentinel = self.seed("ready", None)
        self.foreign_owner, self.foreign_folder, self.foreign_project = uuid4(), uuid4(), uuid4()
        with self.database.session() as value:
            value.add(User(id=self.foreign_owner, name="synthetic foreign", email="foreign@example.invalid",
                           password="synthetic-placeholder", verified_at=self.now, created_at=self.now, updated_at=self.now))
            value.flush()
            value.add(Folder(id=self.foreign_folder, owner_id=self.foreign_owner,
                      name="foreign", created_at=self.now, updated_at=self.now))
            value.add(Project(id=self.foreign_project, owner_id=self.foreign_owner,
                      name="foreign", created_at=self.now, updated_at=self.now))
            value.commit()
        self.foreign_file = self.seed(
            "ready", self.foreign_folder, self.foreign_owner)
        self.attach(self.target)
        self.baseline = self.snapshot()
        self.sentinels = {identifier: self.row(
            identifier) for identifier in (self.sentinel, self.foreign_file)}

    def seed(self, status, folder, owner=None):
        identifier = uuid4()
        with self.database.session() as value:
            value.add(File(id=identifier, owner_id=owner or self.user.id, folder_id=folder, name="synthetic",
                           description=None, original_name="synthetic.md", extension=".md", size_bytes=1,
                           status=status, created_at=self.now, updated_at=self.now))
            value.commit()
        self.points(identifier)
        return identifier

    def points(self, identifier):
        self.qdrant.upsert("am05", [PointStruct(id=str(uuid4()), vector=[1., .5, .25],
                                                payload={"file_id": str(identifier), "index": index}) for index in range(2)])

    def attach(self, identifier):
        for project in self.projects:
            self.assertTrue(projects.attach_file(
                self.user.id, project, identifier))

    def ingest(self, content, filename, extension, identifier):
        self.assertEqual(self.depth, 0)
        self.assertEqual(self.row(identifier)["status"], "processing")
        self.points(identifier)
        self.attach(identifier)
        self.assertEqual([item.file.status for item in projects.file_listing(
            self.user.id, self.projects[0]).files if item.file.id == identifier], ["processing"])

    def row(self, identifier) -> Any:
        with self.database.session() as value:
            item = value.get(File, identifier)
            return {column.name: getattr(item, column.name) for column in File.__table__.columns} if item else None

    def links(self, identifier):
        with self.database.session() as value:
            return list(value.scalars(select(ProjectFile.project_id).where(ProjectFile.file_id == identifier)))

    def snapshot(self):
        with self.database.engine.connect() as connection:
            rows = {name: sorted(repr(tuple(row)) for row in connection.execute(select(table)))
                    for name, table in Project.metadata.tables.items()}
        points, cursor = self.qdrant.scroll(
            "am05", limit=100, with_payload=True, with_vectors=True)
        self.assertIsNone(cursor)
        return rows, {str(point.id): point.model_dump() for point in points}

    def preserved(self):
        rows, points = self.snapshot()
        for name in ("users", "folders", "projects", "project_folders"):
            self.assertEqual(rows[name], self.baseline[0][name])
        sentinel_ids = {str(identifier) for identifier in self.sentinels}
        before = {k: v for k, v in self.baseline[1].items(
        ) if v["payload"]["file_id"] in sentinel_ids}
        after = {k: v for k, v in points.items(
        ) if v["payload"]["file_id"] in sentinel_ids}
        self.assertEqual(before, after)
        for identifier, row in self.sentinels.items():
            self.assertEqual(self.row(identifier), row)

    def post(self, folder=None):
        return self.client.post("/files", headers=self.headers, data={"name": "upload", **(
            {"folder_id": str(folder)} if folder else {})}, files={"file": ("synthetic.md", b"synthetic", "text/markdown")})

    def removal(self):
        return self.client.delete(f"/files/{self.target}", headers=self.headers)

    def identifier(self):
        return self.ingestion.call_args.args[-1]

    def test_L01_processing_attachment_root_nested_and_ready_preserve_links(self):
        for folder in (None, self.folder):
            response = self.post(folder)
            self.assertEqual(response.status_code, 201, response.text)
            identifier = UUID(response.json()["id"])
            self.assertEqual(self.row(identifier)["status"], "ready")
            self.assertEqual(self.row(identifier)["folder_id"], folder)
            self.assertEqual(set(self.links(identifier)), set(self.projects))
        self.preserved()

    def test_two_owner_foreign_sources_are_private_and_vectors_preserved(self):
        for identifier in (self.foreign_file, uuid4()):
            response = self.client.put(
                f"/projects/{self.projects[0]}/files/{identifier}", headers=self.headers)
            self.assertEqual((response.status_code, response.json()[
                             "code"]), (404, "FILE_NOT_FOUND"))
            response = self.client.delete(
                f"/files/{identifier}", headers=self.headers)
            self.assertEqual((response.status_code, response.json()[
                             "code"]), (404, "FILE_NOT_FOUND"))
        self.assertEqual(self.snapshot(), self.baseline)

    def test_L02_L03_marker_visibility_admission_snapshot_and_final_cascade(self):
        snapshot = files.ready_source(self.user.id, self.target)
        cleanup = self.storage.delete

        def inspect(identifier):
            self.assertEqual(self.depth, 0)
            self.assertEqual(self.row(identifier)["status"], "deleting")
            self.assertEqual(len(self.links(identifier)), 2)
            for project in self.projects:
                response = self.client.put(
                    f"/projects/{project}/files/{identifier}", headers=self.headers)
                self.assertEqual((response.status_code, response.json()[
                                 "code"]), (409, "FILE_DELETING"))
            with patch("app.routers.files.retrieve", side_effect=AssertionError("unauthorized retrieval")):
                response = self.client.post(
                    f"/files/{identifier}/ask", headers=self.headers, json={"question": "synthetic"})
                self.assertEqual(response.status_code, 409)
            self.assertNotIn(identifier, folders.resolve(
                self.user.id, self.folder, max_files=100).file_ids)
            self.assertEqual(snapshot.file_id, identifier)
            self.assertEqual(self.depth, 0)
            cleanup(identifier)

        with patch.object(self.storage, "delete", side_effect=inspect):
            self.assertEqual(self.removal().status_code, 204)
        self.assertIsNone(self.row(self.target))
        self.assertEqual(self.links(self.target), [])
        self.assertEqual(self.removal().status_code, 404)
        self.preserved()

    def test_L03_deleting_detach_and_retry_timestamp_are_stable(self):
        files.deleting(self.user.id, self.target)
        stamp = self.row(self.target)["updated_at"]
        files.deleting(self.user.id, self.target)
        self.assertEqual(self.row(self.target)["updated_at"], stamp)
        projects.detach_file(self.user.id, self.projects[0], self.target)
        self.assertEqual(self.links(self.target), [self.projects[1]])
        self.assertEqual(projects.file_listing(
            self.user.id, self.projects[1]).files[0].file.status, "deleting")

    def test_L04_cleanup_completed_but_acknowledgement_failed_then_retry(self):
        cleanup = self.storage.delete

        def uncertain(identifier):
            cleanup(identifier)
            raise QdrantConnectionError()

        with patch.object(self.storage, "delete", side_effect=uncertain):
            self.assertEqual(self.removal().status_code, 503)
        self.assertEqual(self.row(self.target)["status"], "deleting")
        self.assertEqual(len(self.links(self.target)), 2)
        self.assertFalse(any(v["payload"]["file_id"] == str(
            self.target) for v in self.snapshot()[1].values()))
        self.assertEqual(self.removal().status_code, 204)
        self.assertEqual(self.links(self.target), [])
        self.preserved()

    def test_L04_cleanup_failure_retains_points_and_all_links(self):
        before = self.snapshot()[1]
        with patch.object(self.storage, "delete", side_effect=QdrantConnectionError()):
            self.assertEqual(self.removal().status_code, 503)
        self.assertEqual(self.snapshot()[1], before)
        self.assertEqual(len(self.links(self.target)), 2)
        self.assertEqual(self.row(self.target)["status"], "deleting")
        self.assertEqual(self.removal().status_code, 204)
        self.preserved()

    def test_L05_final_sql_rollback_retains_links_after_vector_cleanup(self):
        def fail(value):
            if any(isinstance(item, File) and item.id == self.target for item in value.deleted):
                raise SQLAlchemyError("private")

        event.listen(Session, "before_commit", fail)
        try:
            self.assertEqual(self.removal().status_code, 500)
        finally:
            event.remove(Session, "before_commit", fail)
        self.assertEqual(len(self.links(self.target)), 2)
        self.assertEqual(self.row(self.target)["status"], "deleting")
        self.assertEqual(self.removal().status_code, 204)
        self.preserved()

    def test_L06_already_admitted_second_finalizer_is_safe(self):
        files.deleting(self.user.id, self.target)
        files.deleting(self.user.id, self.target)
        for _ in range(2):
            self.storage.delete(self.target)
            files.finish(self.user.id, self.target)
        self.assertEqual(self.links(self.target), [])
        self.assertEqual(self.removal().status_code, 404)
        self.preserved()

    def test_L07_project_delete_and_detach_never_touch_drive_or_vectors(self):
        before = self.snapshot()
        with patch.object(self.storage, "delete", side_effect=AssertionError("Project vector cleanup")):
            for _ in range(2):
                projects.detach_file(
                    self.user.id, self.projects[0], self.target)
                projects.detach_folder(
                    self.user.id, self.projects[0], self.folder)
            projects.delete(self.user.id, self.projects[0])
        after = self.snapshot()
        for name in ("users", "files", "folders"):
            self.assertEqual(before[0][name], after[0][name])
        self.assertEqual(before[1], after[1])
        self.assertEqual(self.links(self.target), [self.projects[1]])

    def test_L08_physical_empty_folder_delete_cascades_only_direct_links(self):
        empty = uuid4()
        with self.database.session() as value:
            value.add(Folder(id=empty, owner_id=self.user.id,
                      name="empty", created_at=self.now, updated_at=self.now))
            value.commit()
        for p in self.projects:
            projects.attach_folder(self.user.id, p, empty)
        with self.database.session() as value:
            value.execute(delete(Folder).where(
                Folder.id == empty, Folder.owner_id == self.user.id))
            value.commit()
        self.assertEqual(self.snapshot(), self.baseline)

    def test_U01_ingestion_failure_explicit_sql_delete_cascades_all_links(self):
        def failed(*args):
            self.ingest(*args)
            raise RuntimeError("private failure")

        self.ingestion.side_effect = failed
        response = self.post()
        self.assertEqual(response.status_code, 500)
        self.assertNotIn("private", response.text)
        self.assertIsNone(self.row(self.identifier()))
        self.assertEqual(self.snapshot(), self.baseline)

    def test_U02_U03_incomplete_compensation_retains_recovery_and_memberships(self):
        for boundary in ("qdrant", "sql"):
            with self.subTest(boundary=boundary), ExitStack() as scope:
                def failed(*args):
                    self.ingest(*args)
                    if boundary == "sql":
                        scope.enter_context(patch.object(
                            Session, "commit", side_effect=SQLAlchemyError("private")))
                    raise RuntimeError("private")

                self.ingestion.side_effect = failed
                if boundary == "qdrant":
                    scope.enter_context(patch.object(
                        self.storage, "delete", side_effect=QdrantConnectionError()))
                self.assertEqual(self.post().status_code, 500)
                identifier = self.identifier()
                self.assertEqual(self.row(identifier)["status"], "processing")
                self.assertEqual(len(self.links(identifier)), 2)
                points = [v for v in self.snapshot()[1].values(
                ) if v["payload"]["file_id"] == str(identifier)]
                self.assertEqual(len(points), 2 if boundary == "qdrant" else 0)
                with self.assertRaises(ApiError):
                    files.ready_source(self.user.id, identifier)
            self.preserved()

    def test_U04_U05_actual_ready_commit_failure_and_lost_acknowledgement(self):
        commit = Session.commit
        for lost in (False, True):
            calls = 0

            def failing(value):
                nonlocal calls
                calls += 1
                if calls == 4:  # processing, two attachments, then ready
                    if lost:
                        commit(value)
                        self.assertEqual(self.row(self.identifier())[
                                         "status"], "ready")
                    raise SQLAlchemyError("private acknowledgement")
                return commit(value)

            cleanup = self.storage.delete

            def inspect(identifier):
                self.assertEqual(self.depth, 0)
                self.assertEqual(self.row(identifier)["status"], "processing")
                self.assertEqual(len(self.links(identifier)), 2)
                cleanup(identifier)

            with patch.object(Session, "commit", new=failing), patch.object(self.storage, "delete", side_effect=inspect):
                self.assertEqual(self.post().status_code, 500)
            self.assertIsNone(self.row(self.identifier()))
            self.assertEqual(self.links(self.identifier()), [])
            self.preserved()

    def test_U06_reconciliation_failure_or_incompatible_state_skips_cleanup(self):
        ready = upload.ready
        for incompatible in (False, True):
            with ExitStack() as scope:
                def unavailable(*args):
                    raise SQLAlchemyError("private")

                def finalizing(identifier, owner):
                    ready(identifier, owner)
                    if incompatible:
                        files.deleting(owner, identifier)
                    else:
                        scope.enter_context(
                            patch("app.pipeline.upload.postgres", side_effect=unavailable))
                    raise SQLAlchemyError("private")

                with patch("app.pipeline.upload.ready", side_effect=finalizing), patch.object(self.storage, "delete") as cleanup:
                    self.assertEqual(self.post().status_code, 500)
                    cleanup.assert_not_called()
                    identifier = self.identifier()
                    self.assertEqual(self.row(identifier)[
                                     "status"], "deleting" if incompatible else "ready")
                    self.assertEqual(len(self.links(identifier)), 2)
            self.preserved()

    def test_prepared_U01_U06_fault_adapter_uses_real_local_transactions(self):
        for case in (f"U{i:02d}" for i in range(1, 7)):
            observed = []

            def ready(identifier):
                self.assertEqual(self.row(identifier)["status"], "ready")
                observed.append(identifier)

            with upload_faults(case, self.ingest, self.storage, lambda identifier: None, ready) as identifiers:
                response = self.post()
                self.assertEqual(response.status_code, 500)
            self.assertEqual(len(identifiers), 1)
            identifier = next(iter(identifiers))
            row = self.row(identifier)
            if case in {"U01", "U04", "U05"}:
                self.assertIsNone(row)
                self.assertEqual(self.links(identifier), [])
            else:
                self.assertEqual(
                    row["status"], "ready" if case == "U06" else "processing")
                self.assertEqual(len(self.links(identifier)), 2)
            if case in {"U05", "U06"}:
                self.assertEqual(observed, [identifier])
            self.preserved()
