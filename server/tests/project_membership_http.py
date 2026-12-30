"""Opt-in AM03 native probes; importing/discovering this module performs no live work.

Separate Stage 02 approval, source-matched production startup, an isolated DB
or independently verified retained canonical runtime,
verified server connection target and ledgered fixtures are caller prerequisites.
This helper never creates databases, migrates, seeds, cleans or deploys resources.
"""
import re
import httpx
from uuid import UUID
from threading import Barrier
from time import monotonic, sleep
from urllib.parse import urlsplit
from datetime import datetime, timezone
from typing import Any, Callable, Literal
from concurrent.futures import Future, ThreadPoolExecutor

from sqlalchemy import Engine, text
from sqlalchemy.engine import Connection

from app.core.constants import constants

from tests.projects_live import validate


Kind = Literal["files", "folders"]
Checkpoint = Callable[[dict[str, Any]], None]


def target(origin: str, database: str, ledger: dict[str, Any]) -> None:
    """Allow normal stores only with an explicit canonical retained-runtime ledger."""
    retained = ledger.get('retained')
    if retained is None:
        validate(database)

        return
    if not isinstance(retained, dict) or set(retained) != {'service', 'container', 'image', 'database', 'origin'}:
        raise ValueError('Incomplete retained runtime identity')
    if retained['service'] != 'atlas-server-1' or not isinstance(retained['container'], str) or not isinstance(retained['image'], str) or not re.fullmatch(r'[0-9a-f]{64}', retained['container']) or not re.fullmatch(r'sha256:[0-9a-f]{64}', retained['image']):
        raise ValueError('Unexpected retained runtime identity')
    if database != constants.postgres.POSTGRES_DB or retained['database'] != database or retained['origin'] != origin or origin != f'http://127.0.0.1:{constants.app.PORT}':
        raise ValueError('Unexpected retained normal target')
    if ledger.get('database') != database or ledger.get('origin') != origin:
        raise ValueError('Retained fixture ledger target differs')


def guard(engine: Engine, origin: str, database: str, owner: UUID, project: UUID,
          resource: UUID, kind: Kind, ledger: dict[str, Any]) -> None:
    """Require an approved target and exact ledgered, owner-scoped fixture IDs."""
    target(origin, database, ledger)
    parsed = urlsplit(origin)
    if parsed.scheme != "http" or parsed.hostname != "127.0.0.1" or parsed.port is None or parsed.path not in {"", "/"} or (
            parsed.username or parsed.password or parsed.query or parsed.fragment):
        raise ValueError(
            "Expected an explicitly approved loopback HTTP origin")
    if kind not in {"files", "folders"} or ledger.get("database") != database or ledger.get("origin") != origin:
        raise ValueError("Unexpected native probe target")
    if any(str(identifier) not in ledger.get(key, []) for key, identifier in (
            ("owners", owner), ("projects", project), (kind, resource))):
        raise ValueError("Probe fixture is not ledgered")

    with engine.connect() as connection:
        if connection.execute(text("SELECT current_database()")).scalar_one() != database:
            raise ValueError(
                "Native probe connected to an unexpected database")
        if connection.execute(text("SELECT id FROM projects WHERE id=:project AND owner_id=:owner"),
                              {"project": project, "owner": owner}).scalar_one_or_none() != project:
            raise ValueError("Expected a ledgered owned Project")
        if connection.execute(text(f"SELECT id FROM {kind} WHERE id=:resource AND owner_id=:owner"),
                              {"resource": resource, "owner": owner}).scalar_one_or_none() != resource:
            raise ValueError("Expected a ledgered owned source")


def state(connection: Connection, kind: Kind, project: UUID, resource: UUID, owner: UUID) -> list[dict[str, Any]]:
    """Read exact committed association identities and timestamps without logging tokens."""
    if kind not in {"files", "folders"}:
        raise ValueError("Unexpected association type")
    singular = "file" if kind == "files" else "folder"

    return [dict(row) for row in connection.execute(text(
        f"SELECT project_id, {singular}_id, owner_id, created_at FROM project_{kind} "
        f"WHERE project_id=:project AND {singular}_id=:resource AND owner_id=:owner"
    ), {"project": project, "resource": resource, "owner": owner}).mappings()]


def request(origin: str, token: str, method: str, path: str) -> httpx.Response:
    """Bound each actual HTTP request and avoid proxy/environment credentials."""
    with httpx.Client(base_url=origin, timeout=25, trust_env=False) as client:
        return client.request(method, path, headers={"Authorization": "Bearer " + token})


def duplicates(engine: Engine, origin: str, token: str, database: str, owner: UUID,
               project: UUID, resource: UUID, kind: Kind, ledger: dict[str, Any], checkpoint: Checkpoint) -> None:
    """Start two real PUTs together and require one committed creation and one no-op."""
    guard(engine, origin, database, owner, project, resource, kind, ledger)
    with engine.connect() as observer:
        if state(observer, kind, project, resource, owner):
            raise ValueError(
                "Concurrent duplicate probe requires an absent association")
    barrier = Barrier(2, timeout=5)
    path = f"/projects/{project}/{kind}/{resource}"

    def add() -> httpx.Response:
        barrier.wait()

        return request(origin, token, "PUT", path)

    with ThreadPoolExecutor(max_workers=2) as workers:
        futures = [workers.submit(add) for _ in range(2)]
        responses = [future.result(timeout=30) for future in futures]
    if sorted(response.status_code for response in responses) != [201, 204] or any(response.content for response in responses):
        raise AssertionError(
            "Concurrent PUTs did not return empty 201/204 outcomes")
    with engine.connect() as observer:
        first = state(observer, kind, project, resource, owner)
    if len(first) != 1:
        raise AssertionError(
            "Concurrent PUTs did not commit exactly one association")
    repeated = request(origin, token, "PUT", path)
    with engine.connect() as observer:
        after = state(observer, kind, project, resource, owner)
    if repeated.status_code != 204 or repeated.content or first != after:
        raise AssertionError("Duplicate PUT changed the committed association")
    checkpoint({"event": "duplicates_committed", "kind": kind,
               "statuses": [201, 204], "rows": after})


def snapshot(observer: Connection) -> dict[str, Any]:
    """Capture isolated sessions and their native locks in one observation statement."""
    observer.rollback()
    return observer.execute(text("""
        WITH activity AS MATERIALIZED (
            SELECT pid, backend_start::text, backend_xid::text, xact_start::text,
                   query_start::text, state, query, wait_event_type, wait_event,
                   pg_blocking_pids(pid) AS blockers
            FROM pg_stat_activity WHERE datname=current_database() AND pid<>pg_backend_pid()
        ), locks AS MATERIALIZED (
            SELECT pid, locktype, relation::bigint AS relation, page, tuple, transactionid::text, mode, granted, waitstart::text
            FROM pg_locks WHERE pid IN (SELECT pid FROM activity)
        ) SELECT jsonb_build_object('sessions', COALESCE(jsonb_agg(activity), '[]'::jsonb),
            'locks', (SELECT COALESCE(jsonb_agg(locks), '[]'::jsonb) FROM locks),
            'at', clock_timestamp()::text) FROM activity
        """)).scalar_one()


def observed(view: dict[str, Any], target: dict[str, Any],
             first: dict[str, Any] | None = None) -> dict[str, Any] | None:
    """Accept only a unique exact-row direct wait or the identified PUT/DELETE chain."""
    sessions = {row['pid']: row for row in view['sessions']}
    root = sessions.get(target['pid'])
    if root is None or root['backend_start'] != target['backend_start'] or root['backend_xid'] != target['xid'] or (
            root['state'] != 'idle in transaction' or root['blockers']):
        raise AssertionError(
            'Original blocker transaction identity changed or completed')
    locks = view['locks']

    def locked(pid: int, kind: str, granted: bool) -> bool:
        return any(row['pid'] == pid and row['locktype'] == kind and row['granted'] == granted and (
            row['relation'] == target['relation'] and row['page'] == target['page'] and row['tuple'] == target['tuple']
            and row['mode'] == 'AccessExclusiveLock' if kind == 'tuple' else
            row['transactionid'] == target['xid'] and row['mode'] == (
                'ExclusiveLock' if granted else 'ShareLock')
        ) for row in locks)

    if not locked(target['pid'], 'transactionid', True):
        raise AssertionError('Original blocker transaction lock missing')

    def worker(row: dict[str, Any]) -> bool:
        return (row['state'] == 'active' and row['wait_event_type'] == 'Lock'
                and f"FROM {target['table']}" in row['query'] and 'FOR UPDATE' in row['query']
                and datetime.fromisoformat(row['query_start']) >= datetime.fromisoformat(target['submitted']))

    excluded = {target['pid']}
    if first is not None:
        put = sessions.get(first['pid'])
        if put is None or any(put[key] != first[key] for key in ('backend_start', 'xact_start', 'query_start')) or (
                not worker(put) or put['blockers'] != [
                    target['pid']] or not locked(put['pid'], 'tuple', True)
                or not locked(put['pid'], 'transactionid', False)):
            raise AssertionError(
                'Identified PUT no longer waits on the original Project blocker')
        excluded.add(first['pid'])
    candidates = [row for row in sessions.values() if row['pid']
                  not in excluded and worker(row)]
    if len(candidates) > 1:
        raise AssertionError('Ambiguous native HTTP worker identities')
    if not candidates:
        return None
    row = candidates[0]
    if first is not None and datetime.fromisoformat(row['query_start']) < datetime.fromisoformat(target['delete_submitted']):
        raise AssertionError(
            'DELETE candidate predates its controlled dispatch')
    expected = first['pid'] if first is not None else target['pid']
    if row['blockers'] != [expected]:
        raise AssertionError(
            'Worker has an unrelated or incomplete blocking chain')
    if first is None:
        valid = locked(row['pid'], 'tuple', True) and locked(
            row['pid'], 'transactionid', False)
    else:
        valid = locked(row['pid'], 'tuple', False)
    if not valid:
        raise AssertionError(
            'Worker is not waiting on the exact ledgered row/transaction')
    return row


def waiting(observer: Connection, blocker: int, future: Future[httpx.Response],
            excluded: set[int] | None = None, *, target: dict[str, Any] | None = None,
            first: dict[str, Any] | None = None, pending: list[Future[httpx.Response]] | None = None,
            checkpoint: Checkpoint | None = None) -> dict[str, Any]:
    """Require an observed native lock wait before a bounded deadline."""
    deadline = monotonic() + 10
    while monotonic() < deadline:
        if future.done() or any(item.done() for item in (pending or [])):
            raise AssertionError(
                'HTTP mutation completed before the required lock wait')
        if target is not None:
            view = snapshot(observer)
            if checkpoint is not None:
                checkpoint({'event': 'native_lock_snapshot', 'snapshot': view,
                            'pending': [not item.done() for item in (pending or [future])]})
            row = observed(view, target, first)
            if future.done() or any(item.done() for item in (pending or [])):
                raise AssertionError(
                    'HTTP mutation completed during native lock observation')
            if row is not None:
                return row
            sleep(0.05)
            continue
        observer.rollback()
        rows = observer.execute(text(
            "SELECT pid, query, wait_event_type, wait_event FROM pg_stat_activity "
            "WHERE datname=current_database() AND :blocker=ANY(pg_blocking_pids(pid)) AND wait_event_type='Lock'"
        ), {"blocker": blocker}).mappings().all()
        for row in rows:
            if row["pid"] not in (excluded or set()) and not future.done():
                return dict(row)
        if future.done():
            raise AssertionError(
                "HTTP mutation completed before the required lock wait")
        sleep(0.05)

    raise AssertionError("Required native lock wait was not observed")


def serialization(engine: Engine, origin: str, token: str, database: str, owner: UUID,
                  project: UUID, resource: UUID, kind: Kind, ledger: dict[str, Any],
                  checkpoint: Checkpoint, *, lock: Literal["project", "file"] = "project",
                  method: Literal["PUT", "DELETE"] = "PUT", ordered_remove: bool = False) -> None:
    """Observe Project/File blocking and optionally order a PUT before a queued DELETE.

    Use a distinct initially absent association for PUT probes, and an existing
    association for DELETE probes. The caller retains exact fixture cleanup.
    Release the blocker before awaiting or joining HTTP workers on every path.
    """
    guard(engine, origin, database, owner, project, resource, kind, ledger)
    if lock not in {"project", "file"} or method not in {"PUT", "DELETE"} or (
            lock == "file" and (kind != "files" or method != "PUT" or ordered_remove)) or (
            ordered_remove and method != "PUT"):
        raise ValueError("Unexpected native locking probe")
    path = f"/projects/{project}/{kind}/{resource}"
    with engine.connect() as blocker, engine.connect() as observer:
        before = state(observer, kind, project, resource, owner)
        if bool(before) != (method == "DELETE"):
            raise ValueError("Unexpected initial association state")
        observer.rollback()
        table, identifier = ("projects", project) if lock == "project" else (
            "files", resource)
        transaction = blocker.begin()
        workers = ThreadPoolExecutor(max_workers=2)
        futures: list[Future[httpx.Response]] = []
        try:
            blocker.execute(text(f"SELECT id FROM {table} WHERE id=:id AND owner_id=:owner FOR UPDATE"),
                            {"id": identifier, "owner": owner}).one()
            identity = dict(blocker.execute(text('SELECT pid, backend_start::text, backend_xid::text AS xid '
                                                 'FROM pg_stat_activity WHERE pid=pg_backend_pid()')).mappings().one())
            location = dict(blocker.execute(text(f'SELECT tableoid::oid AS relation, ctid::text AS location, xmax::text AS xmax '
                                                 f'FROM {table} WHERE id=:id AND owner_id=:owner'), {'id': identifier, 'owner': owner}).mappings().one())
            if location['xmax'] != identity['xid']:
                raise AssertionError(
                    'Intended row is not locked by the blocker transaction')
            page, position = map(
                int, location['location'].strip('()').split(','))
            target = dict(identity, table=table, relation=location['relation'], page=page, tuple=position,
                          owner=str(owner), identifier=str(identifier), submitted=blocker.scalar(text('SELECT clock_timestamp()::text')))
            initial = snapshot(observer)
            if any(row['pid'] != identity['pid'] and row['state'] != 'idle' for row in initial['sessions']):
                raise AssertionError(
                    'Native fixture database has concurrent active client work')
            checkpoint({'event': 'exclusive_probe_entry', 'snapshot': initial})
            pid = identity['pid']
            checkpoint({"event": "blocker_acquired", "lock": lock,
                       "pid": pid, "method": method, 'target': target})
            futures.append(workers.submit(
                request, origin, token, method, path))
            first = waiting(
                observer, pid, futures[0], target=target, pending=futures, checkpoint=checkpoint)
            if f"FROM {table}" not in first["query"]:
                raise AssertionError("Worker blocked on an unexpected query")
            checkpoint({"event": "native_wait_observed",
                       "lock": lock, "waiting": first})
            if ordered_remove:
                if not transaction.is_active:
                    raise AssertionError(
                        'Project blocker completed before DELETE submission')
                target['delete_submitted'] = blocker.scalar(
                    text('SELECT clock_timestamp()::text'))
                checkpoint({'event': 'delete_submitted', 'utc': datetime.now(timezone.utc).isoformat(),
                            'put_pid': first['pid'], 'blocker_pid': pid})
                futures.append(workers.submit(
                    request, origin, token, "DELETE", path))
                second = waiting(observer, pid, futures[1], target=target, first=first,
                                 pending=futures, checkpoint=checkpoint)
                checkpoint(
                    {"event": "ordered_delete_wait_observed", "waiting": second})
            if not transaction.is_active or any(future.done() for future in futures):
                raise AssertionError(
                    'Transaction/HTTP worker completed before controlled release')
            transaction.commit()
            checkpoint({"event": "blocker_committed"})
            responses = [future.result(timeout=30) for future in futures]
            expected = [201, 204] if ordered_remove else [
                201 if method == "PUT" else 204]
            if [response.status_code for response in responses] != expected or any(response.content for response in responses):
                raise AssertionError(
                    "Native mutation returned an unexpected outcome")
            observer.rollback()
            after = state(observer, kind, project, resource, owner)
            if len(after) != (0 if ordered_remove or method == "DELETE" else 1):
                raise AssertionError(
                    "Committed association state differs from controlled ordering")
            checkpoint({"event": "serialization_committed",
                       "statuses": expected, "before": before, "after": after})
        finally:
            try:
                if transaction.is_active:
                    transaction.rollback()
                    checkpoint({'event': 'blocker_rolled_back'})
            finally:
                workers.shutdown(wait=True, cancel_futures=True)
                checkpoint({'event': 'workers_settled', 'done': [
                           future.done() for future in futures]})
