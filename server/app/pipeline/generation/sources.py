from uuid import UUID
from dataclasses import dataclass

from app.schemas.generation import Citation
from app.schemas.retrieval import RetrievedChunk
from app.schemas.scope import AuthorizedFileScope, FileSource

from app.errors.generation import GenerationError


@dataclass(frozen=True, slots=True)
class Source:
    """Keep immutable provider context beside its trusted public provenance."""

    text: str
    citation: Citation


def bind(scope: AuthorizedFileScope, chunks: list[RetrievedChunk]) -> tuple[Source, ...]:
    """Validate the whole ranked response against a canonical request-start snapshot."""
    try:
        if not isinstance(scope, AuthorizedFileScope) or not isinstance(scope.files, tuple):
            raise ValueError()

        names: dict[UUID, str] = {}
        for file in scope.files:
            if (not isinstance(file, FileSource) or not isinstance(file.file_id, UUID)
                    or not isinstance(file.file_name, str) or not file.file_name.strip()
                    or file.file_id in names):
                raise ValueError()

            names[file.file_id] = file.file_name

        sources = []
        identities: set[tuple[UUID, int]] = set()
        for index, chunk in enumerate(chunks):
            if not isinstance(chunk, RetrievedChunk):
                raise ValueError()

            chunk = RetrievedChunk.model_validate(
                chunk.model_dump(warnings=False), strict=True)
            identity = (chunk.file_id, chunk.chunk_index)
            if chunk.file_id not in names or identity in identities:
                raise ValueError()

            identities.add(identity)
            sources.append(Source(text=chunk.text, citation=Citation(
                index=index, file_id=chunk.file_id, file_name=names[chunk.file_id],
                chunk_index=chunk.chunk_index, page=chunk.page, heading=chunk.heading,
                section=chunk.section, excerpt=chunk.display_text,
            )))

        return tuple(sources)
    except Exception:
        raise GenerationError() from None
