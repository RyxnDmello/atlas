"""AM03 recorder and strict native consumers reused for retained acceptance."""
import json
import time
from copy import deepcopy
from datetime import datetime, timezone

from tests.project_telemetry import validate

RESERVED = {'recorder_received_utc', 'recorder_monotonic_ns'}


def record_event(ledger, path, event):
    """Freeze callback data, preserving callback-owned UTC independently of receipt."""
    assert isinstance(event, dict) and isinstance(event.get('event'), str)
    assert not RESERVED.intersection(event), 'Recorder metadata collision'
    value = deepcopy(event)
    if value['event'] in {'native_lock_snapshot', 'exclusive_probe_entry'}:
        validate(value['snapshot'])
    value['recorder_received_utc'] = datetime.now(timezone.utc).isoformat()
    value['recorder_monotonic_ns'] = time.monotonic_ns()
    encoded = json.dumps(
        dict(ledger, events=[*ledger['events'], value]), indent=2, default=str)
    path.write_text(encoded, encoding='utf-8')
    ledger['events'].append(value)


def audit_probes(ledger, expected, *, preflight=False):
    """Require completed genuine probe records, exact observation edges and cleanup."""
    from tests.project_membership_http import observed
    names = ['project-files-PUT', 'project-folders-PUT-ordered-DELETE'] if preflight else [
        'duplicate-files', 'duplicate-folders', 'project-files-PUT', 'project-folders-DELETE',
        'file-files-PUT', 'project-folders-PUT-ordered-DELETE']
    assert expected == names
    events = ledger['events']
    assert events and events[-1]['event'] == 'exact_fixture_cleanup' and events[-1]['all_rows_equal_entry'] is True
    assert events[0]['event'] == 'exact_reserved_ids_absent_before_writes'
    assert all(RESERVED <= set(e)
               for e in events), 'Incomplete recorder metadata'
    monotonic = [e['recorder_monotonic_ns'] for e in events]
    assert all(type(v) is int for v in monotonic) and all(
        a <= b for a, b in zip(monotonic, monotonic[1:]))
    for event in events:
        assert datetime.fromisoformat(
            event['recorder_received_utc']).tzinfo is not None
    starts = [i for i, e in enumerate(events) if e['event'] == 'probe_started']
    assert [events[i]['probe'] for i in starts] == names
    for index, start in enumerate(starts):
        end = starts[index+1] if index+1 < len(starts) else len(events)-1
        passed = [i for i in range(
            start, end) if events[i]['event'] == 'probe_passed']
        assert len(passed) == 1
        assert all(
            e['event'] == 'delete_precondition_attached' for e in events[passed[0]+1:end])
        segment = events[start:passed[0]+1]
        kinds = [e['event'] for e in segment]
        assert kinds[-1] == 'probe_passed' and segment[-1]['probe'] == names[index]
        assert kinds.count('probe_passed') == 1
        if names[index].startswith('duplicate'):
            assert kinds == ['probe_started',
                             'duplicates_committed', 'probe_passed']
            assert segment[1]['statuses'] == [
                201, 204] and len(segment[1]['rows']) == 1
            continue
        ordered = names[index].endswith('ordered-DELETE')
        required = ['probe_started', 'exclusive_probe_entry',
                    'blocker_acquired', 'native_wait_observed']
        if ordered:
            required += ['delete_submitted', 'ordered_delete_wait_observed']
        required += ['blocker_committed', 'serialization_committed',
                     'workers_settled', 'probe_passed']
        assert [v for v in kinds if v != 'native_lock_snapshot'] == required
        target = deepcopy(
            next(e['target'] for e in segment if e['event'] == 'blocker_acquired'))
        assert 'delete_submitted' not in target, 'Earlier checkpoint mutated retroactively'
        first = next(e['waiting']
                     for e in segment if e['event'] == 'native_wait_observed')
        observation = max(i for i, e in enumerate(segment[:kinds.index(
            'native_wait_observed')]) if e['event'] == 'native_lock_snapshot')
        snapshot = segment[observation]
        assert snapshot['pending'] == [True] and observed(
            snapshot['snapshot'], target) == first
        if ordered:
            dispatch = next(
                e for e in segment if e['event'] == 'delete_submitted')
            assert dispatch['put_pid'] == first['pid'] and dispatch['blocker_pid'] == target['pid']
            assert datetime.fromisoformat(dispatch['utc']).tzinfo is not None
            target['delete_submitted'] = dispatch['utc']
            second = next(e['waiting'] for e in segment if e['event']
                          == 'ordered_delete_wait_observed')
            observation = max(i for i, e in enumerate(segment[:kinds.index(
                'ordered_delete_wait_observed')]) if e['event'] == 'native_lock_snapshot')
            snapshot = segment[observation]
            assert snapshot['pending'] == [True, True] and observed(
                snapshot['snapshot'], target, first) == second
        outcome = next(
            e for e in segment if e['event'] == 'serialization_committed')
        expected_status = [201, 204] if ordered else [
            204] if names[index].endswith('DELETE') else [201]
        assert outcome['statuses'] == expected_status
        assert len(outcome['after']) == (
            0 if ordered or expected_status == [204] else 1)
        assert next(e['done'] for e in segment if e['event'] ==
                    'workers_settled') == [True]*(2 if ordered else 1)
    return True


def require_probes(folder, *, preflight=False):
    result = json.loads(
        (folder/'six-probes-result.json').read_text(encoding='utf-8'))
    assert result['result'] == 'PASS' and result['count'] == (
        2 if preflight else 6)
    ledger = json.loads(
        (folder/'fixture-ledger.json').read_text(encoding='utf-8'))
    audit_probes(ledger, result['probes'], preflight=preflight)
    return result
