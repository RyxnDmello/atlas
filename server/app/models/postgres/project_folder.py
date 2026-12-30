from uuid import UUID
from datetime import datetime

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import DateTime, ForeignKeyConstraint, Index

from app.models.postgres.base import Base


class ProjectFolder(Base):
    """Reference one canonical folder without copying or expanding its contents."""

    __tablename__ = "project_folders"
    __table_args__ = (
        ForeignKeyConstraint(
            ["project_id", "owner_id"], ["projects.id", "projects.owner_id"],
            ondelete="CASCADE", name="fk_project_folders_project_id_owner_id_projects"),
        ForeignKeyConstraint(
            ["folder_id", "owner_id"], ["folders.id", "folders.owner_id"],
            ondelete="CASCADE", name="fk_project_folders_folder_id_owner_id_folders"),
        Index("ix_project_folders_folder_id_owner_id", "folder_id", "owner_id"),
    )

    project_id: Mapped[UUID] = mapped_column(primary_key=True)
    folder_id: Mapped[UUID] = mapped_column(primary_key=True)
    owner_id: Mapped[UUID] = mapped_column()
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
