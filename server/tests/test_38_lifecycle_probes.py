"""AM05 verification-tool rejection tests; no native connections or Docker."""
import json
import unittest
from uuid import uuid4
from typing import Any
from pathlib import Path
from copy import deepcopy
from unittest.mock import Mock, patch
from tempfile import TemporaryDirectory

from tests import project_lifecycle_probes as probes
from tests import project_lifecycle_native as prepared
from tests import test_35_project_membership as membership


class ToolingTests(unittest.TestCase):
    def test_native_case_matrix_covers_both_kinds_states_and_orderings(self):
        cases = prepared.cases()
        self.assertEqual(len(cases), 23)
        for case in ("C01", "C02", "C03"):
            selected = [item for item in cases if item["case"] == case]
            self.assertEqual({item["kind"]
                             for item in selected}, {"files", "folders"})
            self.assertEqual({item["present"]
                             for item in selected}, {False, True})
        for case in ("C03", "C04", "C06"):
            selected = [item for item in cases if item["case"] == case]
            self.assertEqual(len({item["methods"] for item in selected}), 2)
        self.assertEqual([item["expected"] for item in cases if item["case"] == "C08"], [
                         [204, [204, 404]]])

    def test_unreviewed_native_case_cannot_connect(self):
        engine = Mock()
        with self.assertRaises(ValueError):
            prepared.public_race(engine, "unused", "synthetic", {}, uuid4(
            ), uuid4(), uuid4(), {"case": "invented"}, Mock())
        engine.connect.assert_not_called()

    def test_admission_barrier_rejects_normal_http_client_before_any_request(self):
        client = Mock()
        with self.assertRaises(ValueError):
            prepared.admitted_deletes(
                client, {}, uuid4(), Mock(), Mock(), Mock())
        client.delete.assert_not_called()

    def test_compensation_pause_restores_session_method_and_propagates_deadline(self):
        from threading import Event
        from sqlalchemy import delete
        from sqlalchemy.orm import Session
        from app.models.postgres import File

        identifier = uuid4()
        original = Session.execute
        capture = Mock()
        entered, release = Event(), Mock()
        release.wait.return_value = False
        with patch.object(Session, "execute", return_value=Mock()) as execute:
            with self.assertRaisesRegex(AssertionError, "deadline"), prepared.pause_compensation(identifier, entered, release, capture):
                Session.execute(Mock(), delete(
                    File).where(File.id == identifier))
            self.assertIs(Session.execute, execute)
        self.assertIs(Session.execute, original)
        self.assertTrue(entered.is_set())
        capture.assert_called_once()
        release.wait.assert_called_once_with(timeout=10)

    def test_manifest_rejects_line_endings_content_missing_and_escape(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "input").write_bytes(b"accepted\n")
            expected = {"input": probes.digest(b"accepted\n")}
            self.assertEqual(probes.manifest(root, expected), expected)
            for content in (b"accepted\r\n", b"changed\n"):
                (root / "input").write_bytes(content)
                with self.assertRaises(AssertionError):
                    probes.manifest(root, expected)
            for name in ("missing", "../escape"):
                with self.assertRaises(ValueError):
                    probes.manifest(root, {name: "unused"})

    def test_receipts_freeze_callback_and_preserve_exclusive_namespace(self):
        with TemporaryDirectory() as directory:
            root = Path(directory) / "new"
            recorder = probes.Receipts(root)
            event = {"event": "observed", "values": [1]}
            recorder(event)
            event["values"].append(2)
            recorder({"event": "exact_cleanup", "preserved": True})
            self.assertEqual(probes.receipts(root)[0]["values"], [1])
            with self.assertRaises(FileExistsError):
                probes.Receipts(root)
            recorder.sequence = 0
            with self.assertRaises(FileExistsError):
                recorder({"event": "collision"})

    def test_receipt_integrity_gap_and_missing_cleanup_cannot_pass(self):
        for failure in ("missing_cleanup", "tamper", "gap"):
            with TemporaryDirectory() as directory:
                root = Path(directory) / "new"
                recorder = probes.Receipts(root)
                recorder({"event": "observed"})
                if failure != "missing_cleanup":
                    recorder({"event": "exact_cleanup", "preserved": True})
                if failure == "tamper":
                    path = root / "0000.json"
                    value = json.loads(path.read_text(encoding="utf-8"))
                    value["event"]["event"] = "changed"
                    path.write_text(json.dumps(value), encoding="utf-8")
                if failure == "gap":
                    (root / "0000.json").unlink()
                with self.assertRaises(AssertionError):
                    probes.receipts(root)

    def test_reserved_metadata_and_invalid_events_never_write(self):
        with TemporaryDirectory() as directory:
            root = Path(directory) / "new"
            recorder = probes.Receipts(root)
            for value in ({}, {"event": "x", "receipt": 9}, {"event": "x", "previous": "bad"}):
                with self.assertRaises(ValueError):
                    recorder(value)
            self.assertEqual(list(root.iterdir()), [])

    def test_cleanup_owner_table_and_uuid_guard_precedes_sql(self):
        owner, identifier = uuid4(), uuid4()
        ledger = {"owners": [str(owner)], "ownership": {
            "files": {str(identifier): str(owner)}}}
        probes.owned(ledger, "files", identifier, owner)
        connection = Mock()
        for table, target, actor in (("users", identifier, owner), ("files", uuid4(), owner), ("files", identifier, uuid4())):
            with self.assertRaises(ValueError):
                probes.cleanup(connection, ledger, table, target, actor)
        connection.execute.assert_not_called()

    def test_cleanup_confirms_actual_owner_before_exact_id_delete(self):
        owner, identifier = uuid4(), uuid4()
        ledger = {"owners": [str(owner)], "ownership": {
            "files": {str(identifier): str(owner)}}}
        connection = Mock()
        connection.execute.return_value.scalar_one_or_none.return_value = uuid4()
        with self.assertRaises(ValueError):
            probes.cleanup(connection, ledger, "files", identifier, owner)
        self.assertEqual(connection.execute.call_count, 1)
        connection.reset_mock()
        connection.execute.return_value.scalar_one_or_none.return_value = owner
        probes.cleanup(connection, ledger, "files", identifier, owner)
        statement, params = connection.execute.call_args.args
        self.assertEqual(
            str(statement), "DELETE FROM files WHERE id=:id AND owner_id=:owner")
        self.assertEqual(params, {"id": identifier, "owner": owner})

    def container(self) -> dict[str, Any]:
        return dict(Id="container", Image="image", Config={}, HostConfig={}, Mounts=[], Created="original",
                    NetworkSettings={"Networks": {"atlas": dict(EndpointID="endpoint", MacAddress="mac", IPAddress="ip", Aliases=["server"])}})

    def test_material_comparator_reports_only_approved_endpoint_volatility(self):
        before = self.container()
        self.assertEqual(probes.material(before, deepcopy(before)), [])
        after = deepcopy(before)
        after["NetworkSettings"]["Networks"]["atlas"]["EndpointID"] = "new"
        self.assertEqual(probes.material(before, after), [dict(
            network="atlas", field="EndpointID", before="endpoint", after="new")])

    def test_material_comparator_rejects_stable_drift_or_network_loss(self):
        before = self.container()
        for key in ("Id", "Image", "Config", "HostConfig", "Mounts", "Created"):
            after = deepcopy(before)
            after[key] = "changed"
            with self.assertRaises(AssertionError):
                probes.material(before, after)
        for key in ("IPAddress", "Aliases"):
            after = deepcopy(before)
            after["NetworkSettings"]["Networks"]["atlas"][key] = "changed"
            with self.assertRaises(AssertionError):
                probes.material(before, after)
        after = deepcopy(before)
        after["NetworkSettings"]["Networks"] = {}
        with self.assertRaises(AssertionError):
            probes.material(before, after)

    def test_native_observer_reused_for_wrong_identity_and_missing_edges(self):
        view, target, first = membership.NativeProbeGuardTests().graph()
        self.assertIsNotNone(probes.native.observed(view, target, first))
        for key in ("relation", "page", "tuple"):
            changed = deepcopy(target)
            changed[key] += 1
            with self.assertRaises(AssertionError):
                probes.native.observed(view, changed, first)

    def test_invalid_race_operations_reject_before_connecting(self):
        engine = Mock()
        owner, project, resource = uuid4(), uuid4(), uuid4()
        for operations in ([], [("GET", "/system")]*2, [("DELETE", "/files/foreign")]*2):
            with self.assertRaises(ValueError):
                probes.ordered(engine, "unused", "synthetic", {}, owner,
                               project, resource, "files", operations, Mock())
        engine.connect.assert_not_called()

    def test_observer_timeout_releases_blocker_before_joining_workers(self):
        engine, blocker, observer, transaction, workers = [
            Mock() for _ in range(5)]
        engine.connect.side_effect = [Mock(__enter__=Mock(return_value=blocker), __exit__=Mock(return_value=False)),
                                      Mock(__enter__=Mock(return_value=observer), __exit__=Mock(return_value=False))]
        blocker.begin.return_value = transaction
        blocker.execute.return_value.mappings.return_value.one.side_effect = [
            dict(pid=1, backend_start="start", xid="42"), dict(relation=99, location="(0,1)", xmax="42")]
        blocker.scalar.return_value = "2026-12-21T00:00:00+00:00"
        settled = []
        transaction.rollback.side_effect = lambda: settled.append("rollback")
        workers.shutdown.side_effect = lambda **kwargs: settled.append("join")
        owner, project, resource = uuid4(), uuid4(), uuid4()
        path = f"/projects/{project}/files/{resource}"
        with patch.object(probes.native, "guard"), patch.object(probes.native, "waiting", side_effect=AssertionError("deadline")), patch.object(
                probes, "ThreadPoolExecutor", return_value=workers), self.assertRaisesRegex(AssertionError, "deadline"):
            probes.ordered(engine, "unused", "synthetic", {"database": "reviewed"}, owner, project, resource,
                           "files", [("PUT", path), ("DELETE", path)], Mock())
        self.assertEqual(settled, ["rollback", "join"])
