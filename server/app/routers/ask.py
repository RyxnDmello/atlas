from logging import Logger
from collections.abc import Generator
from fastapi.sse import ServerSentEvent

from app.pipeline.generation.prompt import AskScope
from app.pipeline.generation.grounded import GroundedStream

from app.errors.generation import GenerationError


def emit(stream: GroundedStream | None, scope: AskScope, logger: Logger) -> Generator[ServerSentEvent, None, None]:
    """Share native success/error events while the request dependency owns cleanup."""
    try:
        if stream is None:
            yield ServerSentEvent(event="answer", data={"text": scope.value})
            citations = []
        else:
            for delta in stream:
                if delta:
                    yield ServerSentEvent(event="answer", data={"text": delta})

            citations = stream.citations
    except GenerationError:
        logger.warning("Ask stream category=generation_failed")

        yield ServerSentEvent(
            event="error",
            data={"error": "Generation failed.", "code": "GENERATION_FAILED"},
        )

        return
    except Exception as error:
        logger.error(
            "Ask stream category=unexpected type=%s", type(error).__name__,
        )

        yield ServerSentEvent(
            event="error",
            data={"error": "Generation failed.", "code": "GENERATION_FAILED"},
        )

        return

    yield ServerSentEvent(event="citations", data={"citations": citations})
    yield ServerSentEvent(event="done", data={"status": "completed"})
