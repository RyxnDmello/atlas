from app.errors.api import ApiError


class ProjectNotFoundError(ApiError):
    """Give missing and inaccessible Projects the same public privacy boundary."""

    def __init__(self) -> None:
        super().__init__("Project not found", "PROJECT_NOT_FOUND")
