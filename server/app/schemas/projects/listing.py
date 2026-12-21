from pydantic import BaseModel

from app.schemas.projects.response import ProjectResponse
from app.schemas.projects.membership import ProjectFileResponse, ProjectFolderResponse


class ProjectListResponse(BaseModel):
    """Return the complete owner-scoped Project collection, including an empty list."""

    projects: list[ProjectResponse]


class ProjectFileListResponse(BaseModel):
    """Return all direct file attachments, including an empty collection."""

    files: list[ProjectFileResponse]


class ProjectFolderListResponse(BaseModel):
    """Return all direct folder attachments without expanding descendants."""

    folders: list[ProjectFolderResponse]
