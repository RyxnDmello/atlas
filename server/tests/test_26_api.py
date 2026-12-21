"""Exact application API inventory and unregistered-route behavior without lifespan."""
import json
import unittest
from uuid import uuid4
from pathlib import Path
from copy import deepcopy
from contextlib import closing
from collections import Counter
from unittest.mock import patch

from fastapi import FastAPI
from fastapi.testclient import TestClient
from fastapi.routing import APIRoute, iter_route_contexts

from app.main import app

from app.routers.auth import router as auth
from app.routers.files import router as files
from app.routers.system import router as system
from app.routers.folders import router as folders


INHERITED_OPERATIONS = {
    ("GET", "/system/health"), ("GET", "/system/health/databases"),
    ("GET", "/auth"), ("POST", "/auth/register"), ("POST", "/auth/verify"),
    ("POST", "/auth/resend"), ("POST", "/auth/login"), ("POST", "/auth/refresh"),
    ("POST", "/auth/logout"), ("GET", "/folders"), ("POST", "/folders"),
    ("POST", "/folders/{folder_id}/ask"),
    ("GET", "/folders/{folder_id}"), ("PATCH", "/folders/{folder_id}"),
    ("POST", "/files"), ("GET",
                         "/files/{file_id}"), ("PATCH", "/files/{file_id}"),
    ("DELETE", "/files/{file_id}"), ("POST", "/files/{file_id}/ask"),
}

PROJECT_OPERATIONS = {
    ("POST", "/projects"), ("GET", "/projects"),
    ("GET", "/projects/{project_id}"), ("PATCH", "/projects/{project_id}"),
    ("DELETE", "/projects/{project_id}"),
}
MEMBERSHIP_OPERATIONS = {
    (method, f"/projects/{{project_id}}/{kind}" +
     (f"/{{{singular}_id}}" if method != "GET" else ""))
    for kind, singular in (("files", "file"), ("folders", "folder"))
    for method in ("GET", "PUT", "DELETE")
}
OPERATIONS = INHERITED_OPERATIONS | PROJECT_OPERATIONS | MEMBERSHIP_OPERATIONS


class ApiContractTests(unittest.TestCase):
    """Compare OpenAPI with effective included routes, excluding documentation facilities."""

    def test_pre_membership_contracts_allow_only_approved_schema_additions(self):
        baseline = json.loads((Path(__file__).parent / "fixtures" /
                              "projects_api_before_membership.json").read_text(encoding="utf-8"))
        current = app.openapi()
        self.assertEqual(sum(len(operations)
                         for operations in baseline["paths"].values()), 24)
        self.assertEqual(len(baseline["schemas"]), 27)
        for path, operations in baseline["paths"].items():
            for method, operation in operations.items():
                self.assertEqual(current["paths"][path]
                                 [method], operation, (method, path))
        error_schemas = {"DiagnosticError", "QdrantHealth", "PostgresHealth"}
        approved = error_schemas | {"FileUpload"}
        changed = set()
        file_codes = ["FILE_NOT_FOUND", "FILE_NOT_READY", "INVALID_FILE_TYPE",
                      "INVALID_FILE_SIZE", "FILE_UPLOAD_FAILED"]
        for name, schema in baseline["schemas"].items():
            actual = current["components"]["schemas"][name]
            expected = deepcopy(schema)
            if name in error_schemas:
                # D-AM03.07 permits this single addition, preserving every other
                # value, branch, field and schema attribute in the captured fixture.
                branches = expected["properties"]["code"]["anyOf"]
                matches = [branch for branch in branches if branch.get(
                    "enum") == file_codes]
                self.assertEqual(len(matches), 1, name)
                self.assertNotIn("FILE_DELETING", json.dumps(schema))
                self.assertEqual(json.dumps(actual).count(
                    '"FILE_DELETING"'), 1, name)
                matches[0]["enum"] = ["FILE_DELETING", *file_codes]
            if name == "FileUpload":
                # D-AM03.08 adopts FastAPI 0.166.0's exact upload-file hint.
                self.assertNotIn("format", schema["properties"]["file"])
                expected["properties"]["file"]["format"] = "binary"
            self.assertEqual(actual, expected, name)
            if actual != schema:
                changed.add(name)
        self.assertEqual(changed, approved)

    def test_inherited_operation_documents_and_component_schemas_are_unchanged(self):
        baseline = FastAPI()
        for router in (auth, files, system, folders):
            baseline.include_router(router)
        prior, current = baseline.openapi(), app.openapi()
        for method, path in INHERITED_OPERATIONS:
            self.assertEqual(
                current["paths"][path][method.lower()], prior["paths"][path][method.lower()])
        for name, schema in prior["components"]["schemas"].items():
            self.assertEqual(current["components"]["schemas"][name], schema)

    def test_exact_inventory_in_schema_and_http_registration(self):
        registered = []
        for context in iter_route_contexts(app.routes):
            if not isinstance(context.original_route, APIRoute):
                continue

            methods, path = context.methods, context.path
            assert methods is not None
            assert path is not None
            registered.extend((method, path) for method in methods)

        schema = app.openapi()
        documented = {(method.upper(), path) for path, operations in schema["paths"].items()
                      for method in operations if method in {"get", "post", "patch", "delete", "put", "head", "options"}}
        self.assertEqual(set(registered), OPERATIONS)
        self.assertEqual(documented, OPERATIONS)
        self.assertEqual(len(INHERITED_OPERATIONS), 19)
        self.assertEqual(len(registered), 30)
        self.assertEqual(Counter(path.split("/")[1] for _, path in registered),
                         {"system": 2, "auth": 7, "folders": 5, "files": 5, "projects": 11})
        self.assertNotIn("/drive", schema["paths"])
        self.assertNotIn("/files/{file_id}/query", schema["paths"])
        self.assertFalse({"QueryResponse", "ScoredChunk"} &
                         schema["components"]["schemas"].keys())

    def test_retired_routes_are_framework_404_without_dispatch(self):
        with closing(TestClient(app)) as client, patch("app.pipeline.folders.postgres") as postgres, patch(
                "app.routers.files.retrieve") as retrieve, patch("app.routers.files.ready_source") as ready, patch(
                "app.routers.files.GeminiFlashProvider") as provider, patch("app.routers.files.current") as current:
            for method, path in (("GET", "/drive"), ("GET", f"/drive?folder_id={uuid4()}"),
                                 ("POST", f"/files/{uuid4()}/query"), ("POST", "/files/not-a-uuid/query")):
                for headers in ({}, {"Authorization": "Bearer invalid"}):
                    response = client.request(method, path, headers=headers, json={
                                              "question": "question"})
                    self.assertEqual(response.status_code, 404)
                    self.assertEqual(response.json(), {"detail": "Not Found"})
                    self.assertNotIn("location", response.headers)
            for call in (postgres, retrieve, ready, provider, current):
                call.assert_not_called()

    def test_retained_paths_reject_unregistered_methods(self):
        with closing(TestClient(app)) as client:
            for method, path in (("DELETE", "/folders"), ("PUT", f"/folders/{uuid4()}"),
                                 ("PUT", f"/files/{uuid4()}"), ("GET", f"/files/{uuid4()}/ask")):
                response = client.request(method, path)
                self.assertEqual(response.status_code, 405)
                self.assertEqual(response.json(), {
                                 "detail": "Method Not Allowed"})
