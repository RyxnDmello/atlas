"""Register canonical identity, Drive and Project tables for Alembic discovery."""

from app.models.postgres.user import User
from app.models.postgres.base import Base
from app.models.postgres.file import File
from app.models.postgres.folder import Folder
from app.models.postgres.project import Project
from app.models.postgres.session import Session
from app.models.postgres.project_file import ProjectFile
from app.models.postgres.verification import Verification
from app.models.postgres.project_folder import ProjectFolder

__all__ = ["Base", "File", "Folder", "Project", "ProjectFile",
           "ProjectFolder", "Session", "User", "Verification"]
