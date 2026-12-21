"""Prepared Stage 02 native HTTP lock probe; importing this module performs no live work.

Call only after separate approval, disposable-head/startup acceptance and ledgered
fixture creation. The caller owns fixtures, private evidence and exact cleanup.
Normal deployment acceptance uses the separately approved procedure in MANUAL.
"""
import httpx
from uuid import UUID
from time import monotonic, sleep
from sqlalchemy import Engine, text
from typing import Any, Callable, Literal
from concurrent.futures import ThreadPoolExecutor

from tests.projects_live import validate
from tests.project_membership_http import target


def serialization(engine: Engine, origin: str, token: str, database: str, project: UUID,
                  owner: UUID, method: Literal["PATCH", "DELETE"],
                  checkpoint: Callable[[dict[str, Any]], None], *,
                  ledger: dict[str, Any] | None = None) -> None:
    """Observe a real PG lock wait before release, then assert committed HTTP ordering.

    The database must be isolated or an explicitly identified retained runtime.
    Supply a distinct existing synthetic, ledger-owned Project for each invocation.
    A bounded pg_stat_activity/pg_blocking_pids observation is required; elapsed
    sleep alone cannot pass. Any failure propagates to the acceptance gate.
    """
    if ledger is None:
        validate(database)
    else:
        target(origin, database, ledger)
        if str(owner) not in ledger.get('owners', []) or str(project) not in ledger.get('projects', []):
            raise ValueError('Probe fixture is not ledgered')
    if method not in {"PATCH", "DELETE"}:
        raise ValueError("Only mutation serialization is supported")

    with engine.connect() as blocker, engine.connect() as observer:
        for connection in (blocker, observer):
            actual = connection.execute(
                text("SELECT current_database()")).scalar_one()
            if actual != database:
                raise ValueError(
                    "Native probe connected to an unexpected database")
            connection.rollback()

        transaction = blocker.begin()
        try:
            row = blocker.execute(text(
                "SELECT name, description FROM projects WHERE id=:project AND owner_id=:owner FOR UPDATE"
            ), {"project": project, "owner": owner}).mappings().one()
            pid = blocker.execute(text("SELECT pg_backend_pid()")).scalar_one()
            description = "am02-locked-" + str(project)
            name = "am02-patched-" + str(project)
            blocker.execute(text("UPDATE projects SET description=:description WHERE id=:project AND owner_id=:owner"),
                            {"description": description, "project": project, "owner": owner})
            checkpoint({"event": "blocker_acquired", "project": str(project), "owner": str(owner),
                        "database": database, "method": method, "pid": pid,
                        "original": dict(row)})

            with httpx.Client(base_url=origin, timeout=25, trust_env=False) as client:
                with ThreadPoolExecutor(max_workers=1) as workers:
                    future = workers.submit(client.request, method, f"/projects/{project}",
                                            headers={
                                                "Authorization": "Bearer " + token},
                                            json={"name": name} if method == "PATCH" else None)
                    try:
                        deadline = monotonic() + 15
                        waiting = None
                        while monotonic() < deadline:
                            observer.rollback()
                            waiting = observer.execute(text(
                                "SELECT pid, wait_event_type, wait_event FROM pg_stat_activity "
                                "WHERE datname=current_database() AND :blocker=ANY(pg_blocking_pids(pid)) "
                                "AND wait_event_type='Lock'"
                            ), {"blocker": pid}).mappings().first()
                            if waiting is not None:
                                if future.done():
                                    raise AssertionError(
                                        "HTTP mutation completed while its lock was held")
                                break
                            if future.done():
                                raise AssertionError(
                                    "HTTP mutation did not wait for the owned row lock")
                            sleep(0.05)
                        if waiting is None:
                            raise AssertionError(
                                "No native mutation lock wait observed before deadline")

                        checkpoint({"event": "native_wait_observed", "project": str(project),
                                    "blocker": pid, "waiting": dict(waiting)})
                        transaction.commit()
                        checkpoint({"event": "blocker_committed",
                                   "project": str(project)})
                        response = future.result(timeout=25)
                    finally:
                        if transaction.is_active:
                            transaction.rollback()

            expected = 200 if method == "PATCH" else 204
            if response.status_code != expected:
                raise AssertionError(
                    f"Unexpected mutation status {response.status_code}")
            observer.rollback()
            stored = observer.execute(text(
                "SELECT name, description FROM projects WHERE id=:project AND owner_id=:owner"
            ), {"project": project, "owner": owner}).mappings().first()
            if method == "PATCH":
                body = response.json()
                if stored is None or stored["name"] != name or stored["description"] != description:
                    raise AssertionError(
                        "PATCH did not preserve the committed lock-holder metadata")
                if body["name"] != name or body["description"] != description:
                    raise AssertionError(
                        "PATCH response differs from committed rows")
            elif stored is not None or response.content != b"":
                raise AssertionError(
                    "DELETE did not commit an empty hard-deletion response")

            checkpoint({"event": "mutation_committed", "project": str(project), "method": method,
                        "status": response.status_code, "row": dict(stored) if stored is not None else None})
        finally:
            if transaction.is_active:
                transaction.rollback()
