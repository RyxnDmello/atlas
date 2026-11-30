from uuid import UUID
from typing import Annotated
from collections.abc import Generator

from fastapi import APIRouter, Depends, Query, Request
from fastapi.sse import EventSourceResponse, ServerSentEvent

from app.models.postgres import User
from app.core.logging import get_logger

from app.pipeline.auth.current import current
from app.pipeline.generation.sources import bind
from app.pipeline.retrieval import retrieve_scoped
from app.pipeline.generation.prompt import AskScope
from app.pipeline.generation.grounded import GroundedStream
from app.pipeline.generation.gemini import GeminiFlashProvider
from app.pipeline.folders import create, listing, resolve, update

from app.schemas.folders.query import FolderQuery
from app.schemas.generation import FolderAskRequest
from app.schemas.folders.response import FolderResponse
from app.schemas.folders.listing import FolderListingResponse
from app.schemas.folders.requests import FolderCreate, FolderPatch

from app.routers.ask import emit
from app.routers.validation import AskRoute, ValidationRoute

from app.errors.generation import GenerationError

logger = get_logger(__name__)

router = APIRouter(prefix="/folders",
                   tags=["folders"], route_class=ValidationRoute)


@router.get("", response_model=FolderListingResponse)
def root(query: Annotated[FolderQuery, Query()], user: Annotated[User, Depends(current)]) -> FolderListingResponse:
    """List the authenticated owner's logical root without accepting query selectors."""
    return listing(user.id)


@router.get("/{folder_id}", response_model=FolderListingResponse)
def browse(folder_id: UUID, query: Annotated[FolderQuery, Query()],
           user: Annotated[User, Depends(current)]) -> FolderListingResponse:
    """Resolve an owned folder and its direct children from canonical state."""
    return listing(user.id, folder_id)


@router.post("", status_code=201, response_model=FolderResponse)
def creation(request: FolderCreate, query: Annotated[FolderQuery, Query()],
             user: Annotated[User, Depends(current)]) -> FolderResponse:
    """Create metadata only after authentication and owner-scoped parent resolution."""
    return create(user.id, request)


@router.patch("/{folder_id}", response_model=FolderResponse)
def patch(folder_id: UUID, request: FolderPatch, query: Annotated[FolderQuery, Query()],
          user: Annotated[User, Depends(current)]) -> FolderResponse:
    """Delegate the allowed metadata update without accepting a new location or owner."""
    return update(user.id, folder_id, request)


def prepare(folder_id: UUID, request: Request, body: FolderAskRequest,
            query: Annotated[FolderQuery, Query()]) -> Generator[GroundedStream | None, None, None]:
    """Resolve once and prepare a bounded authorized answer before SSE commitment."""
    scope = resolve(request.state.ask_user.id, folder_id, max_files=100)
    if not scope.files:
        yield None

        return

    chunks = retrieve_scoped(body.question, scope, 12)
    sources = bind(scope, chunks)
    if not chunks:
        yield None

        return

    try:
        provider = GeminiFlashProvider()
        stream = GroundedStream(provider, body.question,
                                sources, AskScope.FOLDER)
    except ValueError:
        raise GenerationError() from None

    try:
        provider.preflight(stream.prompt, list(stream.contexts))
        yield stream
    finally:
        stream.close()


def ask(stream: Annotated[GroundedStream | None, Depends(prepare, scope="request")]) -> Generator[ServerSentEvent, None, None]:
    """Emit the shared native SSE contract with the exact folder fallback."""
    yield from emit(stream, AskScope.FOLDER, logger)


router.add_api_route(
    "/{folder_id}/ask", ask, methods=["POST"], response_class=EventSourceResponse,
    route_class_override=AskRoute,
)
