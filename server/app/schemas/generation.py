from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.schemas.retrieval import QueryRequest


class AskRequest(QueryRequest):
    """Use the same trimmed question and bounded top-k contract as retrieval."""


class FolderAskRequest(BaseModel):
    """Accept only a trimmed question; scope and limits belong to the server."""

    model_config = ConfigDict(extra="forbid")

    question: str = Field(min_length=1)

    @field_validator("question")
    @classmethod
    def trim(cls, value: str) -> str:
        """Reject blank questions without accepting client-controlled selectors."""
        value = value.strip()
        if not value:
            raise ValueError("Question must not be empty")

        return value


class Citation(BaseModel):
    model_config = ConfigDict(frozen=True)

    index: int = Field(ge=0)
    file_id: UUID
    file_name: str = Field(min_length=1)
    chunk_index: int = Field(ge=0)
    page: int | None
    heading: str | None
    section: str | None
    excerpt: str

    @field_validator("file_name")
    @classmethod
    def named(cls, value: str) -> str:
        """Require a canonical name without rewriting the request snapshot."""
        if not value.strip():
            raise ValueError("File name must not be blank")

        return value
