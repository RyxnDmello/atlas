"""Opt-in integrated acceptance primitives; imports never access live services."""
import json
import math
from uuid import UUID
from pathlib import Path
from threading import RLock
from datetime import datetime
from typing import Any, Callable

from tests.project_lifecycle_probes import Receipts, digest


class Journal:
    """Serialize sequence allocation, hashing and exclusive persistence together."""

    def __init__(self, directory: Path):
        self.lock = RLock()
        self.writer = Receipts(directory)
        self.directory = directory

    def __call__(self, event: dict[str, Any]) -> None:
        with self.lock:
            self.writer(event)


def read(directory: Path) -> list[dict[str, Any]]:
    """Reread immutable receipts, including incomplete chains after a failure."""
    previous = None
    values = []
    for index, path in enumerate(sorted(directory.glob('*.json'))):
        data = path.read_bytes()
        value = json.loads(data)
        if path.name != f'{index:04d}.json' or value['receipt'] != index or value['previous'] != previous:
            raise ValueError('Receipt sequence or hash mismatch')
        stamp(value['received'])
        previous = digest(data)
        values.append(value['event'])
    if not values:
        raise ValueError('Empty evidence')

    return values


def stamp(value: str) -> datetime:
    result = datetime.fromisoformat(value)
    if result.tzinfo is None:
        raise ValueError('Timestamp lacks timezone')

    return result


def snapshot(value: dict[str, Any]) -> None:
    """Require bounded independent SQL/vector observations and complete raw state."""
    times = [stamp(value[key]) for key in (
        'started', 'sql_started', 'sql_ended', 'qdrant_started', 'qdrant_ended', 'ended')]
    if times != sorted(times) or not value['atomicity']:
        raise ValueError('Invalid observation bounds')
    tables = {'files', 'folders', 'projects',
              'project_files', 'project_folders'}
    if set(value['rows']) != tables or not value['owners']:
        raise ValueError('Incomplete canonical state')
    for owner in value['owners']:
        UUID(owner)
    for table, rows in value['rows'].items():
        for row in rows:
            if row['owner_id'] not in value['owners']:
                raise ValueError('Wrong owner in captured state')
            stamp(row['created_at'])
            if table.startswith('project_'):
                UUID(row['project_id'])
                UUID(row['file_id' if table == 'project_files' else 'folder_id'])
            else:
                UUID(row['id'])
                _ = row['name'], row['description']
                stamp(row['updated_at'])
            if table == 'files' and row['status'] not in {'processing', 'ready', 'deleting'}:
                raise ValueError('Unknown file status')
    for point in value['points']:
        UUID(point['payload']['file_id'])
        if not point['id'] or not isinstance(point['vector'], list) or len(point['vector']) != 1024:
            raise ValueError('Invalid vector shape')
        if not all(type(number) in {int, float} and math.isfinite(number) for number in point['vector']):
            raise ValueError('Invalid vector value')


def evidence(directory: Path, phases: set[str], *, terminal: bool = False) -> list[dict[str, Any]]:
    """Reject premature success, missing states and cleanup preceding validation."""
    values = read(directory)
    states = [value for value in values if value['event'] == 'canonical_state']
    if not phases <= {value['phase'] for value in states}:
        raise ValueError('Missing mandatory phase')
    for value in states:
        snapshot(value)
    if not any(value['event'] == 'case_passed' for value in values):
        raise ValueError('No executed case outcome')
    if terminal:
        checked = [i for i, value in enumerate(
            values) if value['event'] == 'semantic_evidence_validated']
        cleaned = [i for i, value in enumerate(
            values) if value['event'] == 'exact_cleanup']
        if len(checked) != 1 or cleaned != [len(values) - 1] or checked[0] >= cleaned[0] or values[-1]['preserved'] is not True:
            raise ValueError('Cleanup lacks prior validation or preservation')

    return values


def unchanged(before: dict[str, Any], after: dict[str, Any], sentinels: dict[str, list[str]]) -> None:
    """Compare exact sentinel rows, timestamps, payloads and vectors."""
    for table, identifiers in sentinels.items():
        left = [row for row in before['rows']
                [table] if row['id'] in identifiers]
        right = [row for row in after['rows']
                 [table] if row['id'] in identifiers]
        if len(left) != len(identifiers) or left != right:
            raise ValueError('Sentinel rows or timestamps changed')
    files = sentinels.get('files', [])
    if [point for point in before['points'] if point['payload']['file_id'] in files] != [point for point in after['points'] if point['payload']['file_id'] in files]:
        raise ValueError('Sentinel vectors changed')


def database(actual: str, expected: str, normal: str, absent: set[str]) -> None:
    """Guard every disposable migration/destructive command against actual identity."""
    prefix = 'atlas_projects_verify_'
    suffix = expected.removeprefix(prefix)
    if not expected.startswith(prefix) or UUID(hex=suffix).hex != suffix or len(suffix) != 32:
        raise ValueError('Invalid disposable name')
    if actual != expected or expected == normal or expected not in absent:
        raise ValueError('Unowned or wrong database target')


def run(actions: list[Callable[[], None]], journal: Journal,
        validate: Callable[[], None], cleanup: Callable[[], None],
        settle: Callable[[], None]) -> None:
    """Fail fast; separate necessary failure settlement from validated routine cleanup."""
    try:
        for action in actions:
            action()
        journal({'event': 'case_passed'})
        validate()
        journal({'event': 'semantic_evidence_validated'})
        cleanup()
        journal({'event': 'exact_cleanup', 'preserved': True})
    except BaseException as error:
        journal({'event': 'case_failed', 'category': type(error).__name__})
        try:
            settle()
        except BaseException as failure:
            journal({'event': 'settlement_failed',
                    'category': type(failure).__name__})
            raise failure from error
        raise
