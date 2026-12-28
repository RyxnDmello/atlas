"""Prepared AM05 native races; caller owns authorization, seeding and exact cleanup.

No command-line entrypoint and no work at import. Run only in the retained
packaged environment or as an approved external observer, never during Stage 01.
"""
from uuid import UUID
from typing import Any
from unittest.mock import patch
from threading import Barrier, Event
from contextlib import ExitStack, contextmanager
from concurrent.futures import ThreadPoolExecutor

from sqlalchemy.orm import Session
from sqlalchemy import Engine, text
from sqlalchemy.sql.dml import Delete
from sqlalchemy.exc import SQLAlchemyError

from tests import project_membership_http as native
from tests.project_lifecycle_probes import ordered, owned


def cases() -> list[dict[str, Any]]:
    """Expand duplicate/remove/order permutations without fixed fixture identities."""
    result = []
    for kind in ("files", "folders"):
        for present in (False, True):
            for case, methods in (("C01", ("PUT", "PUT")), ("C02", ("DELETE", "DELETE")),
                                  ("C03", ("PUT", "DELETE")), ("C03", ("DELETE", "PUT"))):
                expected = ([204, 204] if case == "C02" or case == "C01" and present else
                            [201, 204] if methods == ("PUT", "PUT") else
                            [204 if present else 201, 204] if methods[0] == "PUT" else [204, 201])
                result.append(dict(case=case, kind=kind, present=present, methods=methods,
                                   expected=expected, final=methods[-1] == "PUT", lock="project"))
        for deletion_first in (False, True):
            result.append(dict(case="C04", kind=kind, present=False,
                               methods=("DELETE_PROJECT", "PUT") if deletion_first else (
                                   "PUT", "DELETE_PROJECT"),
                               expected=[204, 404] if deletion_first else [201, 204], final=False, lock="project"))
    for deletion_first in (False, True):
        result.append(dict(case="C06", kind="files", present=False,
                           methods=("DELETE_FILE", "PUT") if deletion_first else (
                               "PUT", "DELETE_FILE"),
                           expected=[204, [409, 404]] if deletion_first else [201, 204], final=False, lock="file"))
    result.append(dict(case="C08", kind="files", present=False, methods=("DELETE_FILE", "DELETE_FILE"),
                       expected=[204, [204, 404]], final=False, lock="file"))
    return result


def public_race(engine: Engine, origin: str, token: str, ledger: dict[str, Any], owner: UUID,
                project: UUID, resource: UUID, specification: dict[str, Any], checkpoint) -> None:
    """Execute one independently seeded permutation; inspect committed final state.

    C06/C08 may encounter 404 when the first deletion physically finishes before
    the second request's lifecycle admission. This is not proof of two admitted
    deletions: use the separately gated packaged ASGI case for that claim.
    """
    if specification not in cases():
        raise ValueError("Unreviewed public race specification")
    kind = specification["kind"]
    native.guard(engine, origin, ledger["database"],
                 owner, project, resource, kind, ledger)
    with engine.connect() as observer:
        if bool(native.state(observer, kind, project, resource, owner)) != specification["present"]:
            raise ValueError("Wrong fixture initial membership")
    path = f"/projects/{project}/{kind}/{resource}"
    operations = [("DELETE", f"/projects/{project}") if method == "DELETE_PROJECT" else
                  ("DELETE",
                   f"/files/{resource}") if method == "DELETE_FILE" else (method, path)
                  for method in specification["methods"]]
    statuses = ordered(engine, origin, token, ledger, owner, project, resource, kind, operations,
                       checkpoint, lock=specification["lock"])
    for actual, expected in zip(statuses, specification["expected"]):
        if actual not in (expected if isinstance(expected, list) else [expected]):
            raise AssertionError("Unexpected public race status")
    with engine.connect() as observer:
        links = native.state(observer, kind, project, resource, owner)
        if len(links) != int(specification["final"]):
            raise AssertionError("Wrong committed association state")
    checkpoint(dict(event="case_passed", case=specification, statuses=statuses))


def deleting_first(engine: Engine, origin: str, token: str, ledger: dict[str, Any], owner: UUID,
                   project: UUID, resource: UUID, checkpoint) -> None:
    """C05 transition-first: actual SQL-held marker commits before both HTTP PUTs."""
    def transition(connection):
        result = connection.execute(text("UPDATE files SET status='deleting', updated_at=clock_timestamp() "
                                         "WHERE id=:id AND owner_id=:owner AND status='ready'"), {"id": resource, "owner": owner})
        if result.rowcount != 1:
            raise AssertionError(
                "Transition probe requires one owned ready file")

    path = f"/projects/{project}/files/{resource}"
    statuses = ordered(engine, origin, token, ledger, owner, project, resource, "files",
                       [("PUT", path)]*2, checkpoint, lock="file", mutation=transition)
    if statuses != [409, 409]:
        raise AssertionError("Deleting transition failed admission gate")
    checkpoint(dict(event="case_passed", case="C05-transition-first",
               evidence_class="native SQL + actual HTTP", statuses=statuses))


@contextmanager
def pause_compensation(identifier: UUID, entered: Event, release: Event, capture):
    """Pause the actual compensation SQL DELETE before its commit, in this process only.

    Caller runs actual upload.compensate against real stores. No fabricated commit
    outcome, persistent hook, application overlay or canonical HTTP-process patch.
    """
    original = Session.execute

    def execute(session, statement, *args, **kwargs):
        result = original(session, statement, *args, **kwargs)
        if isinstance(statement, Delete) and getattr(statement.table, "name", None) == "files" and identifier in statement.compile().params.values():
            capture(session)
            entered.set()
            if not release.wait(timeout=10):
                raise AssertionError("Compensation commit pause deadline")
        return result

    with patch.object(Session, "execute", new=execute):
        yield


def compensation_first(engine: Engine, origin: str, token: str, ledger: dict[str, Any], owner: UUID,
                       project: UUID, resource: UUID, compensate, checkpoint) -> None:
    """C07 real compensated DELETE holds its row while an actual HTTP PUT waits.

    Requires a processing fixture and a callback invoking actual packaged
    upload.compensate(resource, owner, False), with real exact-file cleanup.
    Attachment-first is established by ordered public PUTs before that same
    compensation callback; incomplete cases use U02/U03 process-local faults.
    """
    native.guard(engine, origin, ledger["database"],
                 owner, project, resource, "files", ledger)
    owned(ledger, "files", resource, owner)
    target: dict[str, Any] = {}
    entered, release = Event(), Event()
    with engine.connect() as observer:
        location = dict(observer.execute(text("SELECT tableoid::oid AS relation, ctid::text AS location FROM files "
                                              "WHERE id=:id AND owner_id=:owner AND status='processing'"),
                                         {"id": resource, "owner": owner}).mappings().one())
        observer.rollback()

        def capture(session):
            identity = dict(session.connection().execute(text("SELECT pid, backend_start::text, backend_xid::text AS xid "
                                                              "FROM pg_stat_activity WHERE pid=pg_backend_pid()")).mappings().one())
            page, position = map(
                int, location["location"].strip("()").split(","))
            target.update(identity, table="files", relation=location["relation"], page=page, tuple=position,
                          submitted=session.connection().scalar(text("SELECT clock_timestamp()::text")))
            checkpoint(
                dict(event="compensation_delete_uncommitted", target=target))

        workers = ThreadPoolExecutor(max_workers=2)
        futures = []
        try:
            with pause_compensation(resource, entered, release, capture):
                futures.append(workers.submit(compensate))
                if not entered.wait(timeout=10) or futures[0].done():
                    raise AssertionError(
                        "Actual compensation never reached held SQL DELETE")
                futures.append(workers.submit(
                    native.request, origin, token, "PUT", f"/projects/{project}/files/{resource}"))
                waiting = native.waiting(
                    observer, target["pid"], futures[1], target=target, pending=futures, checkpoint=checkpoint)
                checkpoint(
                    dict(event="compensation_put_wait_observed", waiting=waiting))
                release.set()
                futures[0].result(timeout=30)
                response = futures[1].result(timeout=30)
                if response.status_code != 404:
                    raise AssertionError(
                        "Attachment after compensated deletion did not return 404")
                observer.rollback()
                if native.state(observer, "files", project, resource, owner):
                    raise AssertionError(
                        "Compensation left direct memberships")
                if observer.scalar(text("SELECT id FROM files WHERE id=:id"), {"id": resource}) is not None:
                    raise AssertionError(
                        "Compensation did not physically remove its canonical row")
                checkpoint(dict(event="case_passed",
                           case="C07-compensation-first", status=404))
        finally:
            release.set()
            workers.shutdown(wait=True, cancel_futures=True)
            checkpoint(dict(event="workers_settled", done=[
                       future.done() for future in futures]))


@contextmanager
def upload_faults(case: str, ingest, storage, processing, committed_ready):
    """U01-U06 process-local failures around actual packaged transactions and stores.

    The supplied ingestion callback either runs the real installed pipeline or
    ledgered deterministic seeding; label that evidence explicitly. Observers
    must use independent sessions. No normal HTTP-process modification occurs.
    """
    from app.pipeline import upload
    from app.models.postgres import File
    from app.errors.qdrant import QdrantConnectionError

    if case not in {f"U{i:02d}" for i in range(1, 7)}:
        raise ValueError("Unreviewed upload fault")
    identifiers: set[UUID] = set()
    commit, execute, cleanup = Session.commit, Session.execute, storage.delete
    ready_seen = False

    def ingestion(content, filename, extension, identifier):
        identifiers.add(identifier)
        processing(identifier)
        result = ingest(content, filename, extension, identifier)
        if case in {"U01", "U02", "U03"}:
            raise RuntimeError("Injected ingestion boundary failure")
        return result

    def committing(session):
        nonlocal ready_seen
        rows = [item for item in session.identity_map.values(
        ) if isinstance(item, File) and item.id in identifiers]
        if any(item.status == "ready" for item in rows) and not ready_seen:
            ready_seen = True
            if case == "U04":
                raise SQLAlchemyError("Injected precommit failure")
            if case in {"U05", "U06"}:
                identifier = rows[0].id
                commit(session)
                committed_ready(identifier)
                raise SQLAlchemyError("Injected lost ready acknowledgement")
        if case == "U06" and ready_seen and any(item.status == "processing" for item in rows):
            raise SQLAlchemyError("Injected reconciliation failure")
        return commit(session)

    def executing(session, statement, *args, **kwargs):
        if case == "U03" and isinstance(statement, Delete) and getattr(statement.table, "name", None) == "files" and identifiers.intersection(statement.compile().params.values()):
            raise SQLAlchemyError("Injected compensation SQL failure")
        return execute(session, statement, *args, **kwargs)

    def cleaning(identifier):
        if case == "U02" and identifier in identifiers:
            raise QdrantConnectionError()
        return cleanup(identifier)

    with ExitStack() as scope:
        scope.enter_context(patch.object(
            upload, "ingest", side_effect=ingestion))
        scope.enter_context(patch.object(Session, "commit", new=committing))
        scope.enter_context(patch.object(Session, "execute", new=executing))
        scope.enter_context(patch.object(
            storage, "delete", side_effect=cleaning))
        yield identifiers


def admitted_deletes(client, headers, resource: UUID, storage, observe, checkpoint) -> None:
    """L06/C08 two admitted packaged ASGI requests, with a process-local cleanup barrier.

    The callback independently verifies committed deleting and retained links,
    closing its session before returning. Caller bounds isolated SQL connections.
    This cannot inject faults into the normal canonical HTTP process.
    """
    from fastapi.testclient import TestClient
    from app.pipeline import files

    if not isinstance(client, TestClient):
        raise ValueError(
            "Admission barrier requires an isolated packaged ASGI client")
    barrier = Barrier(2, timeout=10)
    cleanup = storage.delete

    def deleting(identifier):
        if identifier != resource:
            raise AssertionError("Unexpected cleanup target")
        observe(identifier)
        barrier.wait()
        return cleanup(identifier)

    workers = ThreadPoolExecutor(max_workers=2)
    futures = []
    try:
        with patch.object(files, "storage", return_value=storage), patch.object(storage, "delete", side_effect=deleting):
            futures = [workers.submit(
                client.delete, f"/files/{resource}", headers=headers) for _ in range(2)]
            responses = [future.result(timeout=30) for future in futures]
            if [response.status_code for response in responses] != [204, 204]:
                raise AssertionError(
                    "Two already admitted deletions did not both complete")
            checkpoint(dict(event="two_admitted_deletes", statuses=[
                       204, 204], evidence_class="packaged ASGI + real stores"))
    finally:
        barrier.abort()
        workers.shutdown(wait=True, cancel_futures=True)
        checkpoint(dict(event="workers_settled", done=[
                   future.done() for future in futures]))
