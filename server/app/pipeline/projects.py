from uuid import UUID
from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app.core.runtime import postgres

from app.schemas.projects.response import ProjectResponse
from app.schemas.projects.listing import ProjectListResponse
from app.schemas.projects.requests import ProjectCreate, ProjectPatch

from app.models.postgres import Project

from app.errors.project import ProjectNotFoundError
from app.errors.postgres import PostgresOperationError


def owned(session: Session, project_id: UUID, owner_id: UUID, *, lock: bool = False) -> Project:
    """Resolve owner and identity together, locking only an intended mutation."""
    query = select(Project).where(
        Project.id == project_id, Project.owner_id == owner_id)
    if lock:
        query = query.with_for_update()

    project = session.scalar(query)
    if project is None:
        raise ProjectNotFoundError()

    return project


def create(owner_id: UUID, request: ProjectCreate) -> ProjectResponse:
    """Commit server-owned identity and equal UTC metadata timestamps before success."""
    try:
        with postgres().session() as session:
            now = datetime.now(timezone.utc)
            project = Project(owner_id=owner_id, name=request.name,
                              description=request.description, created_at=now, updated_at=now)
            session.add(project)
            session.flush()
            result = ProjectResponse.model_validate(project)
            session.commit()

            return result
    except SQLAlchemyError:
        raise PostgresOperationError() from None


def listing(owner_id: UUID) -> ProjectListResponse:
    """Read all owned metadata without ordering, pagination, joins or explicit locks."""
    try:
        with postgres().session() as session:
            projects = session.scalars(
                select(Project).where(Project.owner_id == owner_id))

            return ProjectListResponse(projects=[ProjectResponse.model_validate(item) for item in projects])
    except SQLAlchemyError:
        raise PostgresOperationError() from None


def read(owner_id: UUID, project_id: UUID) -> ProjectResponse:
    """Return only owned Project metadata, hiding foreign and missing identities alike."""
    try:
        with postgres().session() as session:
            return ProjectResponse.model_validate(owned(session, project_id, owner_id))
    except SQLAlchemyError:
        raise PostgresOperationError() from None


def update(owner_id: UUID, project_id: UUID, request: ProjectPatch) -> ProjectResponse:
    """Lock and patch supplied metadata in one transaction, advancing every valid PATCH."""
    try:
        with postgres().session() as session:
            project = owned(session, project_id, owner_id, lock=True)
            if request.name is not None:
                project.name = request.name
            if "description" in request.model_fields_set:
                project.description = request.description
            project.updated_at = datetime.now(timezone.utc)
            session.flush()
            result = ProjectResponse.model_validate(project)
            session.commit()

            return result
    except SQLAlchemyError:
        raise PostgresOperationError() from None


def delete(owner_id: UUID, project_id: UUID) -> None:
    """Lock and hard-delete only the Project; native foreign keys remove its references."""
    try:
        with postgres().session() as session:
            project = owned(session, project_id, owner_id, lock=True)
            session.delete(project)
            session.commit()
    except SQLAlchemyError:
        raise PostgresOperationError() from None
