"""Deterministic schema/DDL evidence; native Project acceptance is separately opt-in."""
import io
from uuid import UUID
from pathlib import Path
from unittest import TestCase
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock, Mock, patch

from alembic import command
from alembic.config import Config
from alembic.script import ScriptDirectory

from sqlalchemy.schema import CreateTable
from sqlalchemy.dialects import postgresql
from sqlalchemy import ColumnDefault, DateTime, ForeignKeyConstraint, Text, UniqueConstraint, Uuid

from app.models.postgres import Base, File, Project, ProjectFile, ProjectFolder

from tests import projects_live
from tests.postgres_live import expected_metadata, installed_revision


class ProjectMetadataTests(TestCase):
    """Assert the complete persistence contract independently of application checks."""

    def test_exact_columns_types_defaults_and_registration(self) -> None:
        self.assertEqual(set(Base.metadata.tables), {
            "users", "verifications", "sessions", "files", "folders",
            "projects", "project_files", "project_folders"})
        for model, names in (
            (Project, {"id", "owner_id", "name",
             "description", "created_at", "updated_at"}),
            (ProjectFile, {"project_id", "file_id", "owner_id", "created_at"}),
            (ProjectFolder, {"project_id",
             "folder_id", "owner_id", "created_at"}),
        ):
            table = Base.metadata.tables[model.__tablename__]
            self.assertIs(table.metadata, Base.metadata)
            self.assertEqual(set(table.columns.keys()), names)
            self.assertEqual(list(model.__mapper__.relationships), [])
            for column in table.columns:
                with self.subTest(table=table.name, column=column.name):
                    self.assertEqual(
                        column.nullable, column.name == "description")
                    self.assertIsNone(column.server_default)
                    self.assertIsNone(column.onupdate)
                    self.assertIsNone(column.server_onupdate)
                    if column.name == "id":
                        default = column.default
                        assert isinstance(
                            default, ColumnDefault) and callable(default.arg)
                        first, second = default.arg(None), default.arg(None)
                        self.assertIsInstance(first, UUID)
                        assert isinstance(first, UUID)
                        self.assertEqual(first.version, 4)
                        self.assertNotEqual(first, second)
                    else:
                        self.assertIsNone(column.default)
                    if column.name.endswith("_at"):
                        self.assertIsInstance(column.type, DateTime)
                        assert isinstance(column.type, DateTime)
                        self.assertTrue(column.type.timezone)
                    elif column.name in {"name", "description"}:
                        self.assertIsInstance(column.type, Text)
                    else:
                        self.assertIsInstance(column.type, Uuid)

    def test_exact_project_and_file_composite_targets(self) -> None:
        table = Base.metadata.tables[Project.__tablename__]
        self.assertEqual(list(table.primary_key.columns.keys()), ["id"])
        self.assertEqual(table.primary_key.name, "pk_projects")
        self.assertEqual(len(table.constraints), 3)
        self.assertEqual(list(table.indexes), [])
        foreign = next(iter(table.foreign_key_constraints))
        self.assertEqual(foreign.name, "fk_projects_owner_id_users")
        self.assertEqual(list(foreign.columns.keys()), ["owner_id"])
        self.assertEqual(
            [item.target_fullname for item in foreign.elements], ["users.id"])
        self.assertEqual(foreign.ondelete, "RESTRICT")
        for model in (Project, File):
            table = Base.metadata.tables[model.__tablename__]
            self.assertEqual({item.name: tuple(item.columns.keys()) for item in table.constraints
                              if isinstance(item, UniqueConstraint)}, {
                f"uq_{model.__tablename__}_id_owner_id": ("id", "owner_id")})
        files = Base.metadata.tables[File.__tablename__]
        self.assertEqual(
            list(files.primary_key.columns.keys()), ["id"])
        self.assertEqual({item.name for item in files.indexes}, {
            "ix_files_owner_id_folder_id"})

    def test_exact_typed_keys_cascade_direction_and_reverse_indexes(self) -> None:
        for model, resource in ((ProjectFile, "file"), (ProjectFolder, "folder")):
            table = Base.metadata.tables[model.__tablename__]
            self.assertEqual(table.primary_key.name, f"pk_{table.name}")
            self.assertEqual(list(table.primary_key.columns.keys()), [
                             "project_id", f"{resource}_id"])
            self.assertEqual(len(table.constraints), 3)
            expected = {}
            for column, target in (("project_id", "projects"), (f"{resource}_id", f"{resource}s")):
                expected[f"fk_{table.name}_{column}_owner_id_{target}"] = (
                    (column, "owner_id"), (f"{target}.id", f"{target}.owner_id"), "CASCADE")
            self.assertEqual({item.name: (
                tuple(item.columns.keys()), tuple(element.target_fullname for element in item.elements), item.ondelete)
                for item in table.constraints if isinstance(item, ForeignKeyConstraint)}, expected)
            self.assertEqual({item.name: (tuple(item.columns.keys()), item.unique) for item in table.indexes}, {
                f"ix_{table.name}_{resource}_id_owner_id": ((f"{resource}_id", "owner_id"), False)})

    def test_predecessor_metadata_is_exact_and_does_not_mutate_head(self) -> None:
        for revision, count in (("0001_identity", 3), ("0002_drive", 5), ("0003_projects", 8)):
            metadata = expected_metadata(revision)
            self.assertEqual(len(metadata.tables), count)
            if revision == "0001_identity":
                continue
            uniques = {item.name for item in metadata.tables["files"].constraints
                       if isinstance(item, UniqueConstraint)}
            self.assertEqual(
                uniques, {"uq_files_id_owner_id"} if revision == "0003_projects" else set())
            self.assertEqual({item.name for item in metadata.tables["folders"].constraints
                              if isinstance(item, UniqueConstraint)}, {"uq_folders_id_owner_id"})
        self.assertEqual(len(Base.metadata.tables), 8)
        self.assertIn("uq_files_id_owner_id", {
                      item.name for item in Base.metadata.tables[File.__tablename__].constraints})
        with self.assertRaises(AssertionError):
            expected_metadata("unexpected")

    def test_revision_reports_installed_state_and_rejects_unexpected_heads(self) -> None:
        engine = MagicMock()
        query = engine.connect.return_value.__enter__.return_value.execute.return_value
        for revision in ("0001_identity", "0002_drive", "0003_projects"):
            query.scalar_one.return_value = revision
            self.assertEqual(installed_revision(engine), revision)
        query.scalar_one.return_value = "unknown"
        with self.assertRaises(AssertionError):
            installed_revision(engine)


class ProjectMigrationTests(TestCase):
    """Render PostgreSQL SQL offline and retain the predecessor revision boundary."""

    def sql(self, target: str, downgrade: bool = False) -> str:
        """Render explicit revision ranges without a live engine or credential URL."""
        buffer = io.StringIO()
        config = Config(
            str(Path(__file__).resolve().parents[1] / "alembic.ini"), output_buffer=buffer)
        operation = command.downgrade if downgrade else command.upgrade
        with patch("sqlalchemy.create_engine", side_effect=AssertionError("No live engine")):
            operation(config, target, sql=True)

        return buffer.getvalue()

    def test_linear_head_and_revision_ownership(self) -> None:
        script = ScriptDirectory.from_config(Config("alembic.ini"))
        self.assertEqual(script.get_heads(), ["0003_projects"])
        self.assertEqual([item.revision for item in script.walk_revisions()],
                         ["0003_projects", "0002_drive", "0001_identity"])
        revision = script.get_revision("0003_projects")
        assert revision is not None
        self.assertEqual(revision.down_revision, "0002_drive")
        predecessor = self.sql("0001_identity:0002_drive")
        self.assertNotIn("uq_files_id_owner_id", predecessor)
        self.assertNotIn("projects", predecessor)

    def test_incremental_upgrade_matches_all_new_orm_table_ddl(self) -> None:
        sql = self.sql("0002_drive:0003_projects")
        target = "ALTER TABLE files ADD CONSTRAINT uq_files_id_owner_id UNIQUE (id, owner_id)"
        self.assertEqual(sql.count(target), 1)
        self.assertLess(sql.index(target), sql.index(
            "CREATE TABLE project_files"))
        for model in (Project, ProjectFile, ProjectFolder):
            table = Base.metadata.tables[model.__tablename__]
            ddl = str(CreateTable(table).compile(
                dialect=postgresql.dialect()))
            actual = sql[sql.index(f"CREATE TABLE {model.__tablename__} ("):].split(");", 1)[
                0] + ")"
            self.assertCountEqual(
                [line.strip().rstrip(",")
                 for line in ddl.splitlines() if line.strip()],
                [line.strip().rstrip(",") for line in actual.splitlines() if line.strip()])
        self.assertEqual(sql.count("CREATE TABLE "), 3)
        self.assertEqual(sql.count("ON DELETE CASCADE"), 4)
        self.assertEqual(sql.count("ON DELETE RESTRICT"), 1)
        for resource in ("file", "folder"):
            self.assertIn(f"CREATE INDEX ix_project_{resource}s_{resource}_id_owner_id "
                          f"ON project_{resource}s ({resource}_id, owner_id)", sql)
        self.assertEqual(sql.count("CREATE INDEX "), 2)
        for fragment in ("DROP ", "IF NOT EXISTS", "IF EXISTS", "CREATE TYPE", "DEFAULT", "UPDATE files",
                         "UNIQUE (name)", "postgresql+psycopg", "CREATE UNIQUE INDEX"):
            self.assertNotIn(fragment, sql)

    def test_fresh_upgrade_and_downgrade_are_dependency_safe(self) -> None:
        fresh = self.sql("head")
        self.assertEqual(fresh.count("CREATE TABLE "), 9)
        self.assertLess(fresh.index("CREATE TABLE files"),
                        fresh.index("ALTER TABLE files ADD"))
        self.assertLess(fresh.index("CREATE TABLE projects"),
                        fresh.index("CREATE TABLE project_files"))
        self.assertLess(fresh.index("CREATE TABLE projects"),
                        fresh.index("CREATE TABLE project_folders"))
        down = self.sql("0003_projects:0002_drive", downgrade=True)
        for table in ("project_files", "project_folders"):
            self.assertLess(down.index(
                f"DROP TABLE {table}"), down.index("DROP TABLE projects"))
        self.assertLess(down.index("DROP TABLE projects"), down.index(
            "ALTER TABLE files DROP CONSTRAINT uq_files_id_owner_id"))
        self.assertEqual(down.count("DROP TABLE "), 3)
        self.assertEqual(down.count("DROP INDEX "), 2)
        for table in ("users", "verifications", "sessions", "files", "folders"):
            self.assertNotIn(f"DROP TABLE {table}", down)
        self.assertNotIn("DROP TYPE", down)


class ProjectAcceptanceSafetyTests(TestCase):
    """Keep prepared native acceptance outside ordinary test discovery and shared stores."""

    def test_names_fail_closed_before_engine_or_subprocess(self) -> None:
        with patch.object(projects_live, "create_engine") as engine, patch.object(projects_live.subprocess, "run") as run:
            for name in ("atlas", "postgres", "atlas_projects_verify_", "atlas_projects_verify_" + "z" * 32,
                         "atlas_projects_verify_" + "A" * 32, 'atlas_projects_verify_' + 'a' * 32 + '"'):
                with self.subTest(name=name), self.assertRaises(ValueError):
                    projects_live.migrate(name, "upgrade", "head")
            engine.assert_not_called()
            run.assert_not_called()

    def test_migration_uses_only_valid_explicit_targets_and_hides_failures(self) -> None:
        name = "atlas_projects_verify_" + "a" * 32
        with patch.object(projects_live.subprocess, "run", return_value=Mock(returncode=1)) as run:
            with self.assertRaisesRegex(RuntimeError, "Disposable Project migration failed"):
                projects_live.migrate(name, "upgrade", "0003_projects")
            self.assertEqual(
                run.call_args.args[0][-2:], ["upgrade", "0003_projects"])
            self.assertEqual(run.call_args.kwargs["env"]["POSTGRES_DB"], name)
            for action, target in (("bad", "head"), ("downgrade", "base")):
                with self.assertRaises(ValueError):
                    projects_live.migrate(name, action, target)
            self.assertEqual(run.call_count, 1)

    def test_failure_after_creation_drops_only_owned_database_and_keeps_ledger(self) -> None:
        name = "atlas_projects_verify_" + "a" * 32
        admin, engine = MagicMock(), Mock()
        connection = admin.connect.return_value.__enter__.return_value
        connection.scalar.return_value = None
        with TemporaryDirectory() as directory:
            ledger = Path(directory) / "ledger.json"
            with patch.object(projects_live, "create_engine", side_effect=[admin, engine]), patch.object(
                    projects_live, "migrate", side_effect=RuntimeError("injected")):
                with self.assertRaisesRegex(RuntimeError, "injected"):
                    projects_live.execute(name, ledger)
            self.assertTrue(ledger.is_file())
            self.assertIn('"absent_before": true',
                          ledger.read_text(encoding="utf-8"))
        self.assertEqual([str(call.args[0]) for call in connection.execute.call_args_list], [
            f'CREATE DATABASE "{name}"', f'DROP DATABASE "{name}"'])
        engine.dispose.assert_called_once_with()
        admin.dispose.assert_called_once_with()

    def test_existing_database_or_ledger_cannot_be_reused_or_dropped(self) -> None:
        name = "atlas_projects_verify_" + "a" * 32
        for existing_database in (True, False):
            admin = MagicMock()
            connection = admin.connect.return_value.__enter__.return_value
            connection.scalar.return_value = 1 if existing_database else None
            with TemporaryDirectory() as directory:
                ledger = Path(directory) / "ledger.json"
                if not existing_database:
                    ledger.write_text("existing", encoding="utf-8")
                error = ValueError if existing_database else FileExistsError
                with patch.object(projects_live, "create_engine", return_value=admin), patch.object(
                        projects_live, "migrate") as migrate, self.assertRaises(error):
                    projects_live.execute(name, ledger)
                migrate.assert_not_called()
                connection.execute.assert_not_called()
                admin.dispose.assert_called_once_with()
