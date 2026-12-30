"""Add canonical Projects and native same-owner direct references."""
from alembic import op
import sqlalchemy as sa

revision = "0003_projects"
down_revision = "0002_drive"
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Establish composite targets before membership foreign keys, without backfill."""
    op.create_unique_constraint(
        "uq_files_id_owner_id", "files", ["id", "owner_id"])
    op.create_table(
        "projects",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("owner_id", sa.Uuid(), nullable=False),
        sa.Column("name", sa.Text(), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id", name="pk_projects"),
        sa.ForeignKeyConstraint(["owner_id"], ["users.id"],
                                ondelete="RESTRICT", name="fk_projects_owner_id_users"),
        sa.UniqueConstraint("id", "owner_id", name="uq_projects_id_owner_id"),
    )
    op.create_table(
        "project_files",
        sa.Column("project_id", sa.Uuid(), nullable=False),
        sa.Column("file_id", sa.Uuid(), nullable=False),
        sa.Column("owner_id", sa.Uuid(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("project_id", "file_id",
                                name="pk_project_files"),
        sa.ForeignKeyConstraint(
            ["project_id", "owner_id"], ["projects.id", "projects.owner_id"],
            ondelete="CASCADE", name="fk_project_files_project_id_owner_id_projects"),
        sa.ForeignKeyConstraint(
            ["file_id", "owner_id"], ["files.id", "files.owner_id"],
            ondelete="CASCADE", name="fk_project_files_file_id_owner_id_files"),
    )
    op.create_index("ix_project_files_file_id_owner_id", "project_files",
                    ["file_id", "owner_id"], unique=False)
    op.create_table(
        "project_folders",
        sa.Column("project_id", sa.Uuid(), nullable=False),
        sa.Column("folder_id", sa.Uuid(), nullable=False),
        sa.Column("owner_id", sa.Uuid(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("project_id", "folder_id",
                                name="pk_project_folders"),
        sa.ForeignKeyConstraint(
            ["project_id", "owner_id"], ["projects.id", "projects.owner_id"],
            ondelete="CASCADE", name="fk_project_folders_project_id_owner_id_projects"),
        sa.ForeignKeyConstraint(
            ["folder_id", "owner_id"], ["folders.id", "folders.owner_id"],
            ondelete="CASCADE", name="fk_project_folders_folder_id_owner_id_folders"),
    )
    op.create_index("ix_project_folders_folder_id_owner_id", "project_folders",
                    ["folder_id", "owner_id"], unique=False)


def downgrade() -> None:
    """Remove associations before their targets and revision-owned File constraint."""
    op.drop_index("ix_project_folders_folder_id_owner_id",
                  table_name="project_folders")
    op.drop_table("project_folders")
    op.drop_index("ix_project_files_file_id_owner_id",
                  table_name="project_files")
    op.drop_table("project_files")
    op.drop_table("projects")
    op.drop_constraint("uq_files_id_owner_id", "files", type_="unique")
