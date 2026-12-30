from uuid import UUID
from typing import Annotated, Any
from collections.abc import Callable, Coroutine
from starlette.concurrency import run_in_threadpool
from fastapi import APIRouter, Query, Request, Response

from app.pipeline.auth.current import current
from app.pipeline.projects import create, delete, listing, read, update
from app.pipeline.projects import attach_file, attach_folder, detach_file, detach_folder, file_listing, folder_listing

from app.routers.validation import ValidationRoute

from app.schemas.projects.query import ProjectQuery
from app.schemas.projects.response import ProjectResponse
from app.schemas.projects.requests import ProjectCreate, ProjectPatch
from app.schemas.projects.listing import ProjectListResponse, ProjectFileListResponse, ProjectFolderListResponse


class ProjectRoute(ValidationRoute):
    """Authenticate once before FastAPI parses Project paths, queries or JSON."""

    def get_route_handler(self) -> Callable[[Request], Coroutine[Any, Any, Response]]:
        handler = super().get_route_handler()

        async def authenticated(request: Request) -> Response:
            request.state.project_user = await run_in_threadpool(current, request)

            return await handler(request)

        return authenticated


router = APIRouter(prefix="/projects",
                   tags=["projects"], route_class=ProjectRoute)


@router.post("", status_code=201, response_model=ProjectResponse)
def creation(request: Request, body: ProjectCreate, query: Annotated[ProjectQuery, Query()]) -> ProjectResponse:
    """Create metadata for the authenticated owner."""
    return create(request.state.project_user.id, body)


@router.get("", response_model=ProjectListResponse)
def collection(request: Request, query: Annotated[ProjectQuery, Query()]) -> ProjectListResponse:
    """List the authenticated owner's complete Project collection."""
    return listing(request.state.project_user.id)


@router.get("/{project_id}", response_model=ProjectResponse)
def detail(request: Request, project_id: UUID, query: Annotated[ProjectQuery, Query()]) -> ProjectResponse:
    """Read owned metadata without expanding membership."""
    return read(request.state.project_user.id, project_id)


@router.patch("/{project_id}", response_model=ProjectResponse)
def metadata(request: Request, project_id: UUID, body: ProjectPatch,
             query: Annotated[ProjectQuery, Query()]) -> ProjectResponse:
    """Delegate one locked metadata transaction."""
    return update(request.state.project_user.id, project_id, body)


@router.delete("/{project_id}", status_code=204, response_class=Response)
def removal(request: Request, project_id: UUID, query: Annotated[ProjectQuery, Query()]) -> Response:
    """Acknowledge an empty success only after the Project deletion commits."""
    delete(request.state.project_user.id, project_id)

    return Response(status_code=204)


@router.get("/{project_id}/files", response_model=ProjectFileListResponse)
def file_collection(request: Request, project_id: UUID, query: Annotated[ProjectQuery, Query()]) -> ProjectFileListResponse:
    """List current metadata for every direct file attachment."""
    return file_listing(request.state.project_user.id, project_id)


@router.put("/{project_id}/files/{file_id}", status_code=201, response_class=Response,
            responses={204: {"description": "Already attached"}})
def file_attachment(request: Request, project_id: UUID, file_id: UUID,
                    query: Annotated[ProjectQuery, Query()]) -> Response:
    """Return the empty committed creation or duplicate outcome."""
    created = attach_file(request.state.project_user.id, project_id, file_id)

    return Response(status_code=201 if created else 204)


@router.delete("/{project_id}/files/{file_id}", status_code=204, response_class=Response)
def file_detachment(request: Request, project_id: UUID, file_id: UUID,
                    query: Annotated[ProjectQuery, Query()]) -> Response:
    """Idempotently remove the direct reference after Project authorization."""
    detach_file(request.state.project_user.id, project_id, file_id)

    return Response(status_code=204)


@router.get("/{project_id}/folders", response_model=ProjectFolderListResponse)
def folder_collection(request: Request, project_id: UUID, query: Annotated[ProjectQuery, Query()]) -> ProjectFolderListResponse:
    """List direct folders without expanding their contents."""
    return folder_listing(request.state.project_user.id, project_id)


@router.put("/{project_id}/folders/{folder_id}", status_code=201, response_class=Response,
            responses={204: {"description": "Already attached"}})
def folder_attachment(request: Request, project_id: UUID, folder_id: UUID,
                      query: Annotated[ProjectQuery, Query()]) -> Response:
    """Attach an owned folder, preserving an existing reference."""
    created = attach_folder(
        request.state.project_user.id, project_id, folder_id)

    return Response(status_code=201 if created else 204)


@router.delete("/{project_id}/folders/{folder_id}", status_code=204, response_class=Response)
def folder_detachment(request: Request, project_id: UUID, folder_id: UUID,
                      query: Annotated[ProjectQuery, Query()]) -> Response:
    """Remove only the selected direct folder reference."""
    detach_folder(request.state.project_user.id, project_id, folder_id)

    return Response(status_code=204)
