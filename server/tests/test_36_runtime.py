"""Negative regressions for actual retained-target, recorder and offline interfaces."""
import sys
import json
import socket
import sqlite3
import unittest
import subprocess
from uuid import uuid4
from typing import Any
from pathlib import Path
from copy import deepcopy
import importlib.metadata
from unittest.mock import Mock, patch
from datetime import datetime, timezone
from tempfile import TemporaryDirectory

from app.core.constants import constants

from tests import offline
from tests.project_telemetry import validate
from tests.project_membership_http import target
from tests.projects_crud_http import serialization
from tests.project_evidence import audit_probes, record_event, require_probes


class RuntimeTests(unittest.TestCase):
    def test_external_and_unregistered_loopback_connections_fail_closed(self):
        with offline.guarded():
            for address in [('127.0.0.1', 5432), ('127.0.0.1', 6333), ('192.0.2.1', 443)]:
                with self.subTest(address=address), socket.socket() as client:
                    with self.assertRaisesRegex(RuntimeError, 'network target'):
                        client.connect(address)
            with self.assertRaisesRegex(RuntimeError, 'name resolution'):
                socket.getaddrinfo('provider.example.invalid', 443)

    def test_only_live_owned_loopback_listener_is_allowed(self):
        with offline.guarded():
            listener = socket.socket()
            listener.bind(('127.0.0.1', 0))
            listener.listen()
            address = listener.getsockname()
            with socket.create_connection(address, timeout=1):
                accepted, _ = listener.accept()
                accepted.close()
            listener.close()
            with socket.socket() as client, self.assertRaisesRegex(RuntimeError, 'network target'):
                client.connect(address)

    def test_child_process_and_disk_database_are_blocked(self):
        with offline.guarded():
            with self.assertRaisesRegex(RuntimeError, 'child process'):
                subprocess.run([sys.executable, '-c', 'raise SystemExit(0)'])
            with self.assertRaisesRegex(RuntimeError, 'in-memory'):
                sqlite3.connect('must-not-exist.db')
            connection = sqlite3.connect(':memory:')
            connection.close()

    def test_package_version_and_import_shadow_are_rejected(self):
        distribution = Mock(version='1.0')
        distribution.locate_file.return_value = Path('/test-overlay')
        with patch.object(importlib.metadata, 'distribution', return_value=distribution):
            for expected in ['2.0', '1.0']:
                with self.assertRaisesRegex(RuntimeError, 'version/path mismatch'):
                    offline.packages({'production': expected},
                                     Path('/production'))

    def retained(self) -> tuple[str, str, dict[str, Any]]:
        database = constants.postgres.POSTGRES_DB
        origin = f'http://127.0.0.1:{constants.app.PORT}'

        return origin, database, dict(database=database, origin=origin, retained=dict(
            service='atlas-server-1', container='a' * 64, image='sha256:' + 'b' * 64,
            database=database, origin=origin))

    def test_retained_target_requires_complete_exact_runtime_and_ledger(self):
        origin, database, ledger = self.retained()
        target(origin, database, ledger)
        with self.assertRaises(ValueError):
            target(origin, database, {})
        for key, value in [('service', 'temporary-server'), ('container', 'short'), ('image', 'latest'),
                           ('database', 'other'), ('origin', 'http://127.0.0.1:18003')]:
            wrong = deepcopy(ledger)
            wrong['retained'][key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                target(origin, database, wrong)
        del ledger['retained']['image']
        with self.assertRaises(ValueError):
            target(origin, database, ledger)

    def test_crud_retained_target_requires_exact_ledgered_project(self):
        origin, database, ledger = self.retained()
        owner, project = uuid4(), uuid4()
        engine = Mock()
        engine.connect.side_effect = RuntimeError(
            'approved connection reached')
        for fields in [{}, {'owners': [str(owner)]}]:
            with self.subTest(fields=fields), self.assertRaisesRegex(ValueError, 'ledgered'):
                serialization(engine, origin, 'unused', database, project, owner,
                              'PATCH', Mock(), ledger={**ledger, **fields})
        engine.connect.assert_not_called()
        ledger.update(owners=[str(owner)], projects=[str(project)])
        with self.assertRaisesRegex(RuntimeError, 'approved connection reached'):
            serialization(engine, origin, 'unused', database, project, owner,
                          'PATCH', Mock(), ledger=ledger)
        with self.assertRaises(ValueError):
            serialization(engine, origin, 'unused', database, project, owner,
                          'PATCH', Mock())

    def test_recorder_freezes_payload_and_preserves_checkpoint_time(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / 'ledger.json'
            ledger = {'events': []}
            payload: dict[str, Any] = dict(
                event='delete_submitted', utc='2026-12-09T16:06:10+00:00', nested={'pids': [1]})
            record_event(ledger, path, payload)
            payload['nested']['pids'].append(2)
            actual = ledger['events'][0]
            self.assertEqual(actual['nested']['pids'], [1])
            self.assertEqual(actual['utc'], '2026-12-09T16:06:10+00:00')
            self.assertNotEqual(actual['utc'], actual['recorder_received_utc'])
            self.assertEqual(json.loads(
                path.read_text(encoding='utf-8')), ledger)
            with patch.object(Path, 'write_text', side_effect=OSError('cannot record')):
                with self.assertRaises(OSError):
                    record_event(ledger, path, dict(event='failure'))
            self.assertEqual(len(ledger['events']), 1)
            for name in ['recorder_received_utc', 'recorder_monotonic_ns']:
                with self.assertRaises(AssertionError):
                    record_event(ledger, path, dict(event='bad', **{name: 1}))

    def test_native_consumer_rejects_incomplete_success_and_wrong_oid_type(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'six-probes-result.json').write_text(json.dumps(
                dict(result='PASS', count=6, probes=[])), encoding='utf-8')
            (root / 'fixture-ledger.json').write_text(json.dumps(dict(events=[])), encoding='utf-8')
            with self.assertRaises(AssertionError):
                require_probes(root)
            with self.assertRaises(AssertionError):
                audit_probes(dict(events=[]), ['project-files-PUT',
                             'project-folders-PUT-ordered-DELETE'], preflight=True)
        stamp = datetime.now(timezone.utc).isoformat()
        view: dict[str, Any] = dict(at=stamp, sessions=[dict(pid=1, backend_start=stamp, query_start=stamp,
                                                             xact_start=stamp, backend_xid='42', query='SELECT 1', state='active', blockers=[],
                                                             wait_event_type=None, wait_event=None)], locks=[dict(pid=1, relation='123', page=0,
                                                                                                                  tuple=1, transactionid='42', locktype='tuple', mode='AccessExclusiveLock',
                                                                                                                  granted=True, waitstart=None)])
        with self.assertRaises(AssertionError):
            validate(view)
        view['locks'][0]['relation'] = 123
        validate(view)
