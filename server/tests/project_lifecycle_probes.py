"""AM05 opt-in native primitives. Importing this module never connects or writes.

The separately authorized caller supplies the retained target, fixtures, tokens,
and exclusive evidence directory. There is no deployment or migration controller.
"""
import json
import hashlib
from uuid import UUID
from pathlib import Path
from copy import deepcopy
from typing import Any, Callable
from sqlalchemy import Engine, text
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor

from tests.project_telemetry import validate
from tests import project_membership_http as native


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def manifest(root: Path, expected: dict[str, str]) -> dict[str, str]:
    """Require exact bytes, no semantic or line-ending equivalence exceptions."""
    actual = {}
    for name, value in expected.items():
        path = (root / name).resolve()
        if not path.is_relative_to(root.resolve()) or not path.is_file():
            raise ValueError(
                "Manifest path escapes reviewed root or is missing")
        actual[name] = digest(path.read_bytes())
        if actual[name] != value:
            raise AssertionError("Exact reviewed input mismatch: " + name)
    return actual


class Receipts:
    """Immutable per-event receipts; callback data and failure evidence are retained."""

    def __init__(self, directory: Path):
        directory.mkdir(exist_ok=False, parents=True)
        self.directory = directory
        self.sequence = 0
        self.previous = None

    def __call__(self, event: dict[str, Any]) -> None:
        if not isinstance(event.get("event"), str) or set(event).intersection({"receipt", "previous", "received"}):
            raise ValueError("Invalid event or reserved receipt metadata")
        frozen = deepcopy(event)
        if "snapshot" in frozen:
            validate(frozen["snapshot"])
        value = dict(event=frozen, receipt=self.sequence, previous=self.previous,
                     received=datetime.now(timezone.utc).isoformat())
        data = json.dumps(value, indent=2).encode("utf-8")
        with (self.directory / f"{self.sequence:04d}.json").open("xb") as stream:
            stream.write(data)
        self.previous = digest(data)
        self.sequence += 1


def receipts(directory: Path) -> list[dict[str, Any]]:
    """Reject gaps, reordered receipts, modified links and incomplete terminal state."""
    previous = None
    events = []
    for index, path in enumerate(sorted(directory.glob("*.json"))):
        data = path.read_bytes()
        value = json.loads(data)
        if path.name != f"{index:04d}.json" or value["receipt"] != index or value["previous"] != previous:
            raise AssertionError("Receipt sequence or integrity mismatch")
        if datetime.fromisoformat(value["received"]).tzinfo is None:
            raise AssertionError("Receipt time lacks timezone")
        previous = digest(data)
        events.append(value["event"])
    if not events or events[-1].get("event") != "exact_cleanup" or events[-1].get("preserved") is not True:
        raise AssertionError(
            "No successful cleanup/preservation terminal receipt")
    return events


def owned(ledger: dict[str, Any], table: str, identifier: UUID, owner: UUID) -> None:
    """Reject arbitrary cleanup IDs, tables, mismatched owners and malformed ledgers."""
    if table not in {"files", "folders", "projects"} or str(owner) not in ledger.get("owners", []):
        raise ValueError("Unledgered fixture owner or table")
    if ledger.get("ownership", {}).get(table, {}).get(str(identifier)) != str(owner):
        raise ValueError("Unledgered fixture or owner mismatch")


def cleanup(connection, ledger: dict[str, Any], table: str, identifier: UUID, owner: UUID) -> None:
    """Delete only one independently confirmed ledger-owned canonical fixture.

    Caller must first clean exact derived File points and separately verify absence.
    Recovery maintenance is not evidence of a public recovery API.
    """
    owned(ledger, table, identifier, owner)
    found = connection.execute(text(f"SELECT owner_id FROM {table} WHERE id=:id"), {
                               "id": identifier}).scalar_one_or_none()
    if found is not None and found != owner:
        raise ValueError("Actual fixture ownership differs from ledger")
    connection.execute(text(f"DELETE FROM {table} WHERE id=:id AND owner_id=:owner"), {
                       "id": identifier, "owner": owner})


def material(before: dict[str, Any], after: dict[str, Any]) -> list[dict[str, Any]]:
    """Strict container identity/config comparison with only recorded endpoint volatility."""
    for key in ("Id", "Image", "Config", "HostConfig", "Mounts", "Created"):
        if key not in before or key not in after or before[key] != after[key]:
            raise AssertionError("Material container drift: " + key)
    left = deepcopy(before["NetworkSettings"]["Networks"])
    right = deepcopy(after["NetworkSettings"]["Networks"])
    if set(left) != set(right):
        raise AssertionError("Network attachment changed")
    changes = []
    for name in left:
        for key in ("EndpointID", "MacAddress"):
            if key not in left[name] or key not in right[name]:
                raise AssertionError("Incomplete network observation")
            old, new = left[name].pop(key), right[name].pop(key)
            if old != new:
                changes.append(
                    dict(network=name, field=key, before=old, after=new))
        if left[name] != right[name]:
            raise AssertionError("Stable network configuration changed")
    return changes


def ordered(engine: Engine, origin: str, token: str, ledger: dict[str, Any], owner: UUID,
            project: UUID, resource: UUID, kind: native.Kind, operations: list[tuple[str, str]],
            checkpoint: Callable[[dict[str, Any]], None], *, lock: str = "project",
            mutation: Callable | None = None) -> list[int]:
    """Observe both actual HTTP workers behind an exact PG row before releasing it.

    Reuse AM03's identity/tuple/transaction/chain consumer and original 10/25/30s
    limits. The historical delete_submitted key means second dispatch even for
    duplicate PUTs. Record actual methods explicitly; never infer HTTP arrival order.
    A mutation callback is SQL-controlled evidence and is labeled separately.
    """
    if lock not in {"project", "file"} or (lock == "file" and kind != "files") or len(operations) != 2:
        raise ValueError("Invalid native race specification")
    allowed = {f"/projects/{project}/{kind}/{resource}",
               f"/projects/{project}", f"/files/{resource}"}
    if any(method not in {"PUT", "DELETE"} or path not in allowed or (
            method == "PUT" and path != f"/projects/{project}/{kind}/{resource}") for method, path in operations):
        raise ValueError("Race operation is outside ledgered public routes")
    database = ledger["database"]
    native.guard(engine, origin, database, owner,
                 project, resource, kind, ledger)
    table, identifier = ("projects", project) if lock == "project" else (
        "files", resource)
    with engine.connect() as blocker, engine.connect() as observer:
        transaction = blocker.begin()
        workers = ThreadPoolExecutor(max_workers=2)
        futures = []
        try:
            blocker.execute(text("SET LOCAL lock_timeout='5s'"))
            blocker.execute(text("SET LOCAL statement_timeout='15s'"))
            blocker.execute(text(f"SELECT id FROM {table} WHERE id=:id AND owner_id=:owner FOR UPDATE"),
                            {"id": identifier, "owner": owner}).one()
            identity = dict(blocker.execute(text("SELECT pid, backend_start::text, backend_xid::text AS xid "
                                                 "FROM pg_stat_activity WHERE pid=pg_backend_pid()")).mappings().one())
            location = dict(blocker.execute(text(f"SELECT tableoid::oid AS relation, ctid::text AS location, xmax::text AS xmax "
                                                 f"FROM {table} WHERE id=:id AND owner_id=:owner"),
                                            {"id": identifier, "owner": owner}).mappings().one())
            if identity["xid"] != location["xmax"]:
                raise AssertionError("Wrong row/transaction lock identity")
            page, position = map(
                int, location["location"].strip("()").split(","))
            target = dict(identity, table=table, relation=location["relation"], page=page, tuple=position,
                          identifier=str(identifier), owner=str(owner), submitted=blocker.scalar(text("SELECT clock_timestamp()::text")))
            checkpoint(
                dict(event="blocker", target=target, operations=operations))
            futures.append(workers.submit(
                native.request, origin, token, *operations[0]))
            first = native.waiting(
                observer, target["pid"], futures[0], target=target, pending=futures, checkpoint=checkpoint)
            checkpoint(dict(event="first_observed", waiting=first))
            target["delete_submitted"] = blocker.scalar(
                text("SELECT clock_timestamp()::text"))
            futures.append(workers.submit(
                native.request, origin, token, *operations[1]))
            second = native.waiting(observer, target["pid"], futures[1], target=target, first=first,
                                    pending=futures, checkpoint=checkpoint)
            checkpoint(dict(event="second_observed", waiting=second))
            if mutation is not None:
                mutation(blocker)
                checkpoint(dict(event="sql_controlled_mutation"))
            if any(future.done() for future in futures):
                raise AssertionError(
                    "Worker completed before observed release")
            transaction.commit()
            checkpoint(dict(event="released"))
            responses = [future.result(timeout=30) for future in futures]
            statuses = [response.status_code for response in responses]
            if any(status >= 500 for status in statuses):
                raise AssertionError("Public race returned server failure")
            checkpoint(dict(event="responses", statuses=statuses))
            return statuses
        finally:
            try:
                if transaction.is_active:
                    transaction.rollback()
                checkpoint(dict(event="blocker_settled"))
            finally:
                workers.shutdown(wait=True, cancel_futures=True)
                checkpoint(dict(event="workers_settled", done=[
                           future.done() for future in futures]))
