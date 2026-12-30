"""AM06 local rejection and orchestration checks, without live stores/providers."""
import json
import unittest
from uuid import uuid4
from typing import Any
from pathlib import Path
from copy import deepcopy
from unittest.mock import Mock
from tempfile import TemporaryDirectory
from concurrent.futures import ThreadPoolExecutor

from tests.project_membership_http import target
from tests import project_acceptance as acceptance


def state() -> dict[str, Any]:
    owner, identifier = str(uuid4()), str(uuid4())
    now = '2026-12-28T00:00:00+00:00'
    row = dict(id=identifier, owner_id=owner, created_at=now, updated_at=now,
               name='synthetic', description=None, status='ready')
    return dict(event='canonical_state', phase='initial', owners=[owner],
                rows=dict(files=[row], folders=[], projects=[],
                          project_files=[], project_folders=[]),
                points=[dict(id=str(uuid4()), payload=dict(
                    file_id=identifier), vector=[1.0] + [0.0] * 1023)],
                atomicity='Independent SQL/Qdrant bounds, no distributed atomicity',
                **{name: now for name in ('started', 'sql_started', 'sql_ended', 'qdrant_started', 'qdrant_ended', 'ended')})


class AcceptanceTests(unittest.TestCase):
    def test_concurrent_receipts_are_contiguous_and_disk_complete(self):
        with TemporaryDirectory() as temporary:
            journal = acceptance.Journal(Path(temporary) / 'receipts')
            with ThreadPoolExecutor(max_workers=8) as workers:
                list(workers.map(lambda index: journal(
                    dict(event='worker', index=index)), range(256)))
            values = acceptance.read(journal.directory)
            self.assertEqual(len(values), 256)
            self.assertEqual({value['index']
                             for value in values}, set(range(256)))

    def test_receipts_refuse_overwrite_and_reserved_fields(self):
        with TemporaryDirectory() as temporary:
            directory = Path(temporary) / 'receipts'
            journal = acceptance.Journal(directory)
            with self.assertRaises(FileExistsError):
                acceptance.Journal(directory)
            for field in ('received', 'previous', 'receipt'):
                with self.subTest(field=field), self.assertRaises(ValueError):
                    journal(dict(event='synthetic', **{field: 'wrong'}))

    def test_chain_corruption_and_missing_receipt_rejected(self):
        for missing in (False, True):
            with self.subTest(missing=missing), TemporaryDirectory() as temporary:
                journal = acceptance.Journal(Path(temporary) / 'receipts')
                journal(dict(event='first'))
                journal(dict(event='second'))
                path = journal.directory / '0000.json'
                if missing:
                    path.unlink()
                else:
                    value = json.loads(path.read_bytes())
                    value['event']['event'] = 'tampered'
                    path.write_text(json.dumps(value), encoding='utf-8')
                with self.assertRaises(ValueError):
                    acceptance.read(journal.directory)

    def test_snapshot_rejects_each_missing_field(self):
        value = state()
        acceptance.snapshot(value)
        for field in value:
            if field in {'event', 'phase'}:
                continue
            changed = deepcopy(value)
            del changed[field]
            with self.subTest(field=field), self.assertRaises((KeyError, ValueError)):
                acceptance.snapshot(changed)

    def test_snapshot_rejects_invalid_times_and_bounds(self):
        for field, wrong in [('ended', '2026-12-27T00:00:00+00:00'),
                             ('sql_started', '2026-12-28T00:00:00'), ('started', 'invalid')]:
            value = state()
            value[field] = wrong
            with self.subTest(field=field), self.assertRaises(ValueError):
                acceptance.snapshot(value)

    def test_snapshot_rejects_vectors_even_with_valid_receipt_hash(self):
        for vector in (None, [], [0.0] * 1023, [float('nan')] * 1024,
                       [float('inf')] * 1024, [True] * 1024):
            value = state()
            value['points'][0]['vector'] = vector
            with self.subTest(vector_type=type(vector).__name__), self.assertRaises(ValueError):
                acceptance.snapshot(value)

    def test_snapshot_rejects_wrong_ownership_and_incomplete_rows(self):
        for field in ('owner_id', 'created_at', 'updated_at', 'name', 'description', 'status'):
            value = state()
            del value['rows']['files'][0][field]
            with self.subTest(field=field), self.assertRaises(KeyError):
                acceptance.snapshot(value)
        value = state()
        value['rows']['files'][0]['owner_id'] = str(uuid4())
        with self.assertRaises(ValueError):
            acceptance.snapshot(value)

    def test_missing_phase_and_premature_pass_rejected(self):
        with TemporaryDirectory() as temporary:
            journal = acceptance.Journal(Path(temporary) / 'receipts')
            journal(state())
            with self.assertRaisesRegex(ValueError, 'outcome'):
                acceptance.evidence(journal.directory, {'initial'})
            journal(dict(event='case_passed'))
            with self.assertRaisesRegex(ValueError, 'phase'):
                acceptance.evidence(journal.directory, {
                                    'initial', 'final_before_cleanup'})

    def test_cleanup_requires_disk_validation_and_terminal_preservation(self):
        for order in ('missing', 'late', 'unpreserved'):
            with self.subTest(order=order), TemporaryDirectory() as temporary:
                journal = acceptance.Journal(Path(temporary) / 'receipts')
                journal(state())
                journal(dict(event='case_passed'))
                if order == 'unpreserved':
                    journal(dict(event='semantic_evidence_validated'))
                journal(dict(event='exact_cleanup',
                        preserved=order != 'unpreserved'))
                if order == 'late':
                    journal(dict(event='semantic_evidence_validated'))
                with self.assertRaises(ValueError):
                    acceptance.evidence(journal.directory, {
                                        'initial'}, terminal=True)

    def test_exact_sentinel_row_timestamp_and_vector_changes_rejected(self):
        before = state()
        sentinels = dict(files=[before['rows']['files'][0]['id']])
        acceptance.unchanged(before, deepcopy(before), sentinels)
        for changed in ('row', 'timestamp', 'vector'):
            after = deepcopy(before)
            if changed == 'row':
                after['rows']['files'] = []
            elif changed == 'timestamp':
                after['rows']['files'][0]['updated_at'] = '2026-12-29T00:00:00+00:00'
            else:
                after['points'][0]['vector'][0] = 0.5
            with self.subTest(changed=changed), self.assertRaises(ValueError):
                acceptance.unchanged(before, after, sentinels)

    def test_disposable_target_actual_identity_and_absent_ledger_guards(self):
        name = 'atlas_projects_verify_' + uuid4().hex
        acceptance.database(name, name, 'atlas', {name})
        for actual, expected, normal, absent in [('atlas', name, 'atlas', {name}),
                                                 (name, name, name, {name}),
                                                 (name, name, 'atlas', set()),
                                                 ('atlas', 'atlas', 'atlas', {'atlas'})]:
            with self.subTest(actual=actual), self.assertRaises(ValueError):
                acceptance.database(actual, expected, normal, absent)

    def test_wrong_retained_target_rejected_before_any_network(self):
        with self.assertRaises(ValueError):
            target('http://127.0.0.1:8080', 'atlas', dict(retained={}))

    def test_failfast_keeps_partial_evidence_and_settles_without_routine_cleanup(self):
        for error in (AssertionError, TimeoutError, RuntimeError):
            with self.subTest(error=error), TemporaryDirectory() as temporary:
                journal = acceptance.Journal(Path(temporary) / 'receipts')
                follower, validate, cleanup, settle = Mock(), Mock(), Mock(), Mock()

                def fail():
                    journal(dict(event='partial_observation'))
                    raise error('synthetic')
                with self.assertRaises(error):
                    acceptance.run([fail, follower], journal,
                                   validate, cleanup, settle)
                follower.assert_not_called()
                validate.assert_not_called()
                cleanup.assert_not_called()
                settle.assert_called_once()
                self.assertEqual([v['event'] for v in acceptance.read(journal.directory)],
                                 ['partial_observation', 'case_failed'])

    def test_validator_failure_prevents_routine_cleanup(self):
        with TemporaryDirectory() as temporary:
            journal = acceptance.Journal(Path(temporary) / 'receipts')
            cleanup, settle = Mock(), Mock()

            def invalid():
                acceptance.evidence(journal.directory, {'missing'})
            with self.assertRaises(ValueError):
                acceptance.run([lambda: journal(state())], journal,
                               invalid, cleanup, settle)
            cleanup.assert_not_called()
            settle.assert_called_once()

    def test_success_orders_disk_reread_before_cleanup(self):
        with TemporaryDirectory() as temporary:
            journal = acceptance.Journal(Path(temporary) / 'receipts')
            order = []

            def validate():
                acceptance.evidence(journal.directory, {'initial'})
                order.append('validated')

            def cleanup():
                self.assertEqual(order, ['validated'])
                order.append('cleaned')
            acceptance.run([lambda: journal(state())],
                           journal, validate, cleanup, Mock())
            acceptance.evidence(journal.directory, {'initial'}, terminal=True)
            self.assertEqual(order, ['validated', 'cleaned'])

    def test_failed_cleanup_cannot_emit_terminal_pass(self):
        with TemporaryDirectory() as temporary:
            journal = acceptance.Journal(Path(temporary) / 'receipts')
            with self.assertRaises(RuntimeError):
                acceptance.run([], journal, Mock(), Mock(
                    side_effect=RuntimeError('synthetic')), Mock())
            self.assertNotIn('exact_cleanup', [
                             v['event'] for v in acceptance.read(journal.directory)])
