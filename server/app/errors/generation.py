from app.errors.api import ApiError


class GenerationError(ApiError):
    """Represent a sanitized provider or stream failure."""

    def __init__(self) -> None:
        """Return a stable failure without provider payloads or request content."""
        super().__init__("Generation failed", "GENERATION_FAILED")


class GenerationInputLimitError(ApiError):
    """Reject oversized model input before committing an SSE response."""

    def __init__(self) -> None:
        """Expose the user-approved safe overflow contract without source details."""
        super().__init__(
            "This question requires more source context than Atlas supports.",
            "GENERATION_INPUT_LIMIT_EXCEEDED",
        )
