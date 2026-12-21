from uuid import UUID
from datetime import datetime, timezone

from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy import and_, delete as remove, select

from app.core.runtime import postgres
from app.pipeline import files, folders

from app.schemas.files.response import FileResponse
from app.schemas.folders.response import FolderResponse
from app.schemas.projects.response import ProjectResponse
from app.schemas.projects.requests import ProjectCreate, ProjectPatch
from app.schemas.projects.membership import ProjectFileResponse, ProjectFolderResponse
from app.schemas.projects.listing import ProjectListResponse, ProjectFileListResponse, ProjectFolderListResponse

from app.models.postgres import File, Folder, Project, ProjectFile, ProjectFolder

from app.errors.project import ProjectNotFoundError
from app.errors.postgres import PostgresOperationError
from app.errors.file import FileDeletingError, FileNotFoundError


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


def file_listing(owner_id: UUID, project_id: UUID) -> ProjectFileListResponse:
    """Read existence, direct links and canonical metadata in one unlocked statement."""
    try:
        with postgres().session() as session:
            rows = session.execute(select(Project.id, ProjectFile, File).select_from(Project).outerjoin(
                ProjectFile, and_(ProjectFile.project_id == Project.id,
                                  ProjectFile.owner_id == Project.owner_id)
            ).outerjoin(File, and_(File.id == ProjectFile.file_id, File.owner_id == ProjectFile.owner_id)).where(
                Project.id == project_id, Project.owner_id == owner_id)).all()
            if not rows:
                raise ProjectNotFoundError()

            result = []
            for _, link, file in rows:
                if link is not None:
                    if file is None or link.created_at is None:
                        raise PostgresOperationError()
                    result.append(ProjectFileResponse(
                        created_at=link.created_at, file=FileResponse.model_validate(file)))

            return ProjectFileListResponse(files=result)
    except SQLAlchemyError:
        raise PostgresOperationError() from None


def folder_listing(owner_id: UUID, project_id: UUID) -> ProjectFolderListResponse:
    """Read a complete direct folder collection without loading descendants."""
    try:
        with postgres().session() as session:
            rows = session.execute(select(Project.id, ProjectFolder, Folder).select_from(Project).outerjoin(
                ProjectFolder, and_(
                    ProjectFolder.project_id == Project.id, ProjectFolder.owner_id == Project.owner_id)
            ).outerjoin(Folder, and_(Folder.id == ProjectFolder.folder_id, Folder.owner_id == ProjectFolder.owner_id)).where(
                Project.id == project_id, Project.owner_id == owner_id)).all()
            if not rows:
                raise ProjectNotFoundError()

            result = []
            for _, link, folder in rows:
                if link is not None:
                    if folder is None or link.created_at is None:
                        raise PostgresOperationError()
                    result.append(ProjectFolderResponse(
                        created_at=link.created_at, folder=FolderResponse.model_validate(folder)))

            return ProjectFolderListResponse(folders=result)
    except SQLAlchemyError:
        raise PostgresOperationError() from None


def attach_file(owner_id: UUID, project_id: UUID, file_id: UUID) -> bool:
    """Lock Project then File and acknowledge only a committed insert or conflict."""
    try:
        with postgres().session() as session:
            owned(session, project_id, owner_id, lock=True)
            file = files.owned(session, file_id, owner_id)
            if file is None:
                raise FileNotFoundError()
            if file.status == "deleting":
                raise FileDeletingError()

            statement = insert(ProjectFile).values(project_id=project_id, file_id=file_id, owner_id=owner_id,
                                                   created_at=datetime.now(timezone.utc)).on_conflict_do_nothing(
                index_elements=[ProjectFile.project_id, ProjectFile.file_id]).returning(ProjectFile.file_id)
            created = session.scalar(statement) is not None
            session.commit()

            return created
    except SQLAlchemyError:
        raise PostgresOperationError() from None


def attach_folder(owner_id: UUID, project_id: UUID, folder_id: UUID) -> bool:
    """Lock the Project and attach an owned folder using native conflict handling."""
    try:
        with postgres().session() as session:
            owned(session, project_id, owner_id, lock=True)
            folders.owned(session, folder_id, owner_id)
            statement = insert(ProjectFolder).values(project_id=project_id, folder_id=folder_id, owner_id=owner_id,
                                                     created_at=datetime.now(timezone.utc)).on_conflict_do_nothing(
                index_elements=[ProjectFolder.project_id, ProjectFolder.folder_id]).returning(ProjectFolder.folder_id)
            created = session.scalar(statement) is not None
            session.commit()

            return created
    except SQLAlchemyError:
        raise PostgresOperationError() from None


def detach_file(owner_id: UUID, project_id: UUID, file_id: UUID) -> None:
    """Remove only the exact direct link without looking up its canonical target."""
    try:
        with postgres().session() as session:
            owned(session, project_id, owner_id, lock=True)
            session.execute(remove(ProjectFile).where(ProjectFile.project_id == project_id,
                                                      ProjectFile.file_id == file_id, ProjectFile.owner_id == owner_id))
            session.commit()
    except SQLAlchemyError:
        raise PostgresOperationError() from None


def detach_folder(owner_id: UUID, project_id: UUID, folder_id: UUID) -> None:
    """Remove only the exact folder link, preserving sources and overlapping links."""
    try:
        with postgres().session() as session:
            owned(session, project_id, owner_id, lock=True)
            session.execute(remove(ProjectFolder).where(ProjectFolder.project_id == project_id,
                                                        ProjectFolder.folder_id == folder_id, ProjectFolder.owner_id == owner_id))
            session.commit()
    except SQLAlchemyError:
        raise PostgresOperationError() from None
