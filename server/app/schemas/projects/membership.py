from datetime import datetime
from pydantic import BaseModel

from app.schemas.files.response import FileResponse
from app.schemas.folders.response import FolderResponse


class ProjectFileResponse(BaseModel):
    """Pair the attachment timestamp with current canonical file metadata."""

    created_at: datetime
    file: FileResponse


class ProjectFolderResponse(BaseModel):
    """Pair the attachment timestamp with current canonical folder metadata."""

    created_at: datetime
    folder: FolderResponse
