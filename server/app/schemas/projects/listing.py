from pydantic import BaseModel

from app.schemas.projects.response import ProjectResponse


class ProjectListResponse(BaseModel):
    """Return the complete owner-scoped Project collection, including an empty list."""

    projects: list[ProjectResponse]
