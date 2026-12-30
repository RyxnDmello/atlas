"""Prepared Stage 02 PostgreSQL acceptance; never run by unittest discovery.

Execution requires separate approval for the named disposable database, its
ledgered fixtures, migration matrix and exact database cleanup. No normal
database migration, application HTTP request or Qdrant access occurs here.
"""
import os
import sys
import json
import argparse
import subprocess
from pathlib import Path
from uuid import UUID, uuid4
from datetime import datetime, timezone

from sqlalchemy.exc import IntegrityError
from sqlalchemy.engine import Connection, Engine
from sqlalchemy import create_engine, delete, insert, select, text, update

from app.db.postgres import url
from app.core.constants import constants

from app.models.postgres import File, Folder, Project, ProjectFile, ProjectFolder, User

from tests.postgres_live import expected_metadata, schema


def validate(name: str) -> None:
    """Reject shared, malformed and configured database names before side effects."""
    suffix = name.removeprefix("atlas_projects_verify_")
    if not name.startswith("atlas_projects_verify_") or len(suffix) != 32:
        raise ValueError("Expected a disposable Project database name")
    try:
        identifier = UUID(hex=suffix)
    except ValueError:
        raise ValueError(
            "Expected a disposable Project database name") from None
    if identifier.hex != suffix or name == constants.postgres.POSTGRES_DB:
        raise ValueError("Expected a disposable Project database name")


def migrate(name: str, action: str, target: str) -> None:
    """Run explicit revisions only against a proven disposable namespace."""
    validate(name)
    if action not in {"upgrade", "downgrade"} or target not in {
        "0002_drive", "0003_projects", "head",
    }:
        raise ValueError("Unexpected Project migration operation")
    if action == "downgrade" and target != "0002_drive":
        raise ValueError(
            "Only the disposable predecessor downgrade is allowed")
    result = subprocess.run(
        [sys.executable, "-m", "alembic", action, target],
        env={**os.environ, "POSTGRES_DB": name}, capture_output=True, text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(
            "Disposable Project migration failed; inspect diagnostics privately")


def rows(engine: Engine, revision: str) -> dict[str, list[tuple]]:
    """Compare all canonical values without printing synthetic or existing rows."""
    metadata = expected_metadata(revision)
    with engine.connect() as connection:
        return {name: [tuple(row) for row in connection.execute(
            select(table).order_by(*table.primary_key.columns)).all()]
            for name, table in metadata.tables.items()}


def reject(connection: Connection, statement, constraint: str | None,
           state: str = "23503") -> None:
    """Require native rejection inside a savepoint so valid committed siblings survive."""
    try:
        with connection.begin_nested():
            connection.execute(statement)
    except IntegrityError as error:
        assert getattr(error.orig, "sqlstate", None) == state
        if constraint is not None:
            assert getattr(getattr(error.orig, "diag", None),
                           "constraint_name", None) == constraint
    else:
        raise AssertionError(
            "Native Project integrity did not reject the write")


def user(identifier: UUID, now: datetime) -> dict:
    """Build explicit synthetic identity values for direct SQL inserts."""
    return dict(id=identifier, name="Synthetic Project acceptance",
                email=f"projects-{identifier.hex}@example.invalid",
                password="synthetic-placeholder", verified_at=now,
                created_at=now, updated_at=now)


def folder(identifier: UUID, owner: UUID, now: datetime, parent: UUID | None = None) -> dict:
    """Build a canonical folder without providing a folder-deletion feature."""
    return dict(id=identifier, owner_id=owner, parent_id=parent, name="same",
                description=None, created_at=now, updated_at=now)


def file(identifier: UUID, owner: UUID, now: datetime,
         location: UUID | None = None, status: str = "ready") -> dict:
    """Use SQL-only files with no derived vectors or persistent original bytes."""
    return dict(id=identifier, owner_id=owner, folder_id=location, name="same",
                description=None, original_name="synthetic.md", extension=".md",
                size_bytes=19, status=status, created_at=now, updated_at=now)


def integrity(engine: Engine, ids: dict[str, UUID]) -> dict[str, str]:
    """Exercise committed direct SQL, independent typed constraints and cascade direction."""
    now = datetime.now(timezone.utc)
    owner, foreign, restricted = (ids[key]
                                  for key in ("owner", "foreign", "restricted"))
    first, second, other, empty, only = (ids[key] for key in (
        "project", "second_project", "foreign_project", "empty_project", "only_project"))
    with engine.begin() as connection:
        for identifier in (owner, foreign, restricted):
            connection.execute(insert(User).values(**user(identifier, now)))
        connection.execute(insert(Folder).values(
            **folder(ids["root"], owner, now)))
        connection.execute(insert(Folder).values(
            **folder(ids["nested"], owner, now, ids["root"])))
        connection.execute(insert(Folder).values(
            **folder(ids["leaf"], owner, now)))
        connection.execute(insert(Folder).values(
            **folder(ids["foreign_folder"], foreign, now)))
        for key, identity, location, status in (
            ("file", owner, ids["nested"], "ready"),
            ("processing", owner, None, "processing"),
            ("deleting", owner, None, "deleting"),
            ("foreign_file", foreign, None, "ready"),
        ):
            connection.execute(insert(File).values(
                **file(ids[key], identity, now, location, status)))
        for identifier, identity in ((first, owner), (second, owner), (other, foreign),
                                     (empty, owner), (only, restricted)):
            connection.execute(insert(Project).values(
                id=identifier, owner_id=identity, name="duplicate", description=None,
                created_at=now, updated_at=now))
        for project, identity, resource in ((first, owner, ids["file"]),
                                            (second, owner, ids["file"]),
                                            (first, owner, ids["processing"]),
                                            (first, owner, ids["deleting"]),
                                            (other, foreign, ids["foreign_file"])):
            connection.execute(insert(ProjectFile).values(
                project_id=project, file_id=resource, owner_id=identity, created_at=now))
        for project, identity, resource in ((first, owner, ids["root"]),
                                            (first, owner, ids["nested"]),
                                            (first, owner, ids["leaf"]),
                                            (second, owner, ids["leaf"]),
                                            (other, foreign, ids["foreign_folder"])):
            connection.execute(insert(ProjectFolder).values(
                project_id=project, folder_id=resource, owner_id=identity, created_at=now))
    before = rows(engine, "0003_projects")
    with engine.begin() as connection:
        for model, resource, target, foreign_target in (
            (ProjectFile, "file_id", ids["file"], ids["foreign_file"]),
            (ProjectFolder, "folder_id", ids["leaf"], ids["foreign_folder"]),
        ):
            valid = dict(project_id=first, owner_id=owner,
                         created_at=now, **{resource: target})
            prefix = model.__tablename__
            reject(connection, insert(model).values(**{**valid, "project_id": other}),
                   f"fk_{prefix}_project_id_owner_id_projects")
            reject(connection, insert(model).values(**{**valid, resource: foreign_target}),
                   f"fk_{prefix}_{resource}_owner_id_{'files' if model is ProjectFile else 'folders'}")
            reject(connection, insert(model).values(**{**valid, "project_id": ids["missing"]}),
                   f"fk_{prefix}_project_id_owner_id_projects")
            reject(connection, insert(model).values(**{**valid, resource: ids["missing"]}),
                   f"fk_{prefix}_{resource}_owner_id_{'files' if model is ProjectFile else 'folders'}")
            reject(connection, insert(model).values(
                **valid), f"pk_{prefix}", "23505")
            for column in ("project_id", resource, "owner_id", "created_at"):
                reject(connection, insert(model).values(
                    **{**valid, column: None}), None, "23502")
        reject(connection, delete(User).where(
            User.id == restricted), "fk_projects_owner_id_users", "23001")
        invalid = dict(id=ids["missing"], owner_id=owner, name="same", description=None,
                       created_at=now, updated_at=now)
        reject(connection, insert(Project).values(**{**invalid, "owner_id": ids["missing"]}),
               "fk_projects_owner_id_users")
        for column in ("id", "owner_id", "name", "created_at", "updated_at"):
            reject(connection, insert(Project).values(
                **{**invalid, column: None}), None, "23502")
    assert rows(engine, "0003_projects") == before
    with engine.begin() as connection:
        connection.execute(update(File).where(
            File.id == ids["file"]).values(status="deleting"))
    after_status = rows(engine, "0003_projects")
    assert after_status["project_files"] == before["project_files"]
    assert after_status["projects"] == before["projects"]
    with engine.begin() as connection:
        connection.execute(delete(ProjectFile).where(
            ProjectFile.project_id == first, ProjectFile.file_id == ids["processing"]))
        connection.execute(delete(ProjectFolder).where(
            ProjectFolder.project_id == first, ProjectFolder.folder_id == ids["root"]))
    after_removal = rows(engine, "0003_projects")
    assert after_removal["files"] == after_status["files"]
    assert after_removal["folders"] == before["folders"]
    assert after_removal["projects"] == before["projects"]
    with engine.begin() as connection:
        connection.execute(delete(File).where(File.id == ids["file"]))
        assert connection.scalar(select(ProjectFile.project_id).where(
            ProjectFile.file_id == ids["file"])) is None
        connection.execute(delete(Folder).where(Folder.id == ids["leaf"]))
        assert connection.scalar(select(ProjectFolder.project_id).where(
            ProjectFolder.folder_id == ids["leaf"])) is None
    after_sources = rows(engine, "0003_projects")
    expected = dict(after_removal)
    metadata = expected_metadata("0003_projects")
    for name, key, identifier in (
        ("files", "id", ids["file"]
         ), ("project_files", "file_id", ids["file"]),
        ("folders", "id", ids["leaf"]
         ), ("project_folders", "folder_id", ids["leaf"]),
    ):
        columns = list(metadata.tables[name].columns.keys())
        expected[name] = [row for row in expected[name]
                          if row[columns.index(key)] != identifier]
    assert after_sources == expected
    with engine.begin() as connection:
        connection.execute(insert(ProjectFile).values(project_id=second, file_id=ids["processing"],
                                                      owner_id=owner, created_at=now))
        connection.execute(insert(ProjectFolder).values(project_id=second, folder_id=ids["nested"],
                                                        owner_id=owner, created_at=now))
    before_project_delete = rows(engine, "0003_projects")
    with engine.begin() as connection:
        connection.execute(delete(Project).where(Project.id == second))
        for model in (ProjectFile, ProjectFolder):
            assert connection.scalar(select(model.project_id).where(
                model.project_id == second)) is None
    after_project_delete = rows(engine, "0003_projects")
    assert after_project_delete["files"] == before_project_delete["files"]
    assert after_project_delete["folders"] == before_project_delete["folders"]
    expected = dict(before_project_delete)
    for name, key in (("projects", "id"), ("project_files", "project_id"), ("project_folders", "project_id")):
        columns = list(expected_metadata(
            "0003_projects").tables[name].columns.keys())
        expected[name] = [row for row in expected[name]
                          if row[columns.index(key)] != second]
    assert after_project_delete == expected
    assert not any(
        row[0] == empty for row in after_project_delete["project_files"])
    assert not any(
        row[0] == empty for row in after_project_delete["project_folders"])

    return {"native_ownership_nulls_duplicates": "passed", "association_direction": "passed",
            "physical_source_cascades": "passed", "project_delete": "passed",
            "metadata_timestamps": "passed", "status_retains_references": "passed"}


def execute(name: str, ledger: Path) -> None:
    """Own one absent-before database; preserve the ledger and drop only that exact DB."""
    validate(name)
    keys = ("owner", "foreign", "restricted", "project", "second_project", "foreign_project",
            "empty_project", "only_project", "root", "nested", "leaf", "foreign_folder",
            "file", "processing", "deleting", "foreign_file", "missing",
            "predecessor_owner", "predecessor_folder", "predecessor_file")
    ids = {key: uuid4() for key in keys}
    admin = create_engine(url(constants.postgres).set(database="postgres"),
                          isolation_level="AUTOCOMMIT", hide_parameters=True,
                          connect_args={"connect_timeout": 5})
    engine = None
    created = False
    try:
        with admin.connect() as connection:
            if connection.scalar(text("SELECT 1 FROM pg_database WHERE datname=:name"), {"name": name}):
                raise ValueError(
                    "Disposable database already exists; refusing reuse")
            with ledger.open("x", encoding="utf-8") as stream:
                json.dump({"database": name, "absent_before": True,
                           "ids": {key: str(value) for key, value in ids.items()}}, stream, indent=2)
            connection.execute(text(f'CREATE DATABASE "{name}"'))
            created = True
        engine = create_engine(url(constants.postgres).set(database=name), hide_parameters=True,
                               connect_args={"connect_timeout": 5})
        migrate(name, "upgrade", "0003_projects")
        schema(engine, "0003_projects")
        engine.dispose()
        engine = None
        validate(name)
        with admin.connect() as connection:
            connection.execute(text(f'DROP DATABASE "{name}"'))
            created = False
            assert connection.scalar(
                text("SELECT 1 FROM pg_database WHERE datname=:name"), {"name": name}) is None
            connection.execute(text(f'CREATE DATABASE "{name}"'))
            created = True
        engine = create_engine(url(constants.postgres).set(database=name), hide_parameters=True,
                               connect_args={"connect_timeout": 5})
        migrate(name, "upgrade", "0002_drive")
        schema(engine, "0002_drive")
        now = datetime.now(timezone.utc)
        with engine.begin() as connection:
            connection.execute(insert(User).values(
                **user(ids["predecessor_owner"], now)))
            connection.execute(insert(Folder).values(**folder(
                ids["predecessor_folder"], ids["predecessor_owner"], now)))
            connection.execute(insert(File).values(**file(
                ids["predecessor_file"], ids["predecessor_owner"], now, ids["predecessor_folder"])))
        predecessor = rows(engine, "0002_drive")
        migrate(name, "upgrade", "0003_projects")
        schema(engine, "0003_projects")
        assert rows(engine, "0002_drive") == predecessor
        result = integrity(engine, ids)
        for table in ("users", "folders", "files"):
            current = rows(engine, "0002_drive")[table]
            assert all(row in current for row in predecessor[table])
        before_reverse = rows(engine, "0002_drive")
        migrate(name, "downgrade", "0002_drive")
        schema(engine, "0002_drive")
        assert rows(engine, "0002_drive") == before_reverse
        migrate(name, "upgrade", "0003_projects")
        schema(engine, "0003_projects")
        assert rows(engine, "0002_drive") == before_reverse
        with engine.connect() as connection:
            for model in (Project, ProjectFile, ProjectFolder):
                assert connection.execute(
                    select(model.__table__)).first() is None
    finally:
        if engine is not None:
            engine.dispose()
        try:
            if created:
                validate(name)
                with admin.connect() as connection:
                    connection.execute(text(f'DROP DATABASE "{name}"'))
                    assert connection.scalar(
                        text("SELECT 1 FROM pg_database WHERE datname=:name"), {"name": name}) is None
        finally:
            admin.dispose()

    print(json.dumps({**result, "fresh_incremental_reversible": "passed",
                      "predecessor_rows_preserved": "passed", "schema": "passed",
                      "disposable_database_absent": "passed"}, sort_keys=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database", required=True)
    parser.add_argument("--ledger", type=Path, required=True)
    parser.add_argument("--execute", action="store_true", required=True,
                        help="Requires separate explicit Stage 02 authorization")
    arguments = parser.parse_args()
    execute(arguments.database, arguments.ledger)
