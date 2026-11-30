from typing import Any
from collections.abc import Callable, Coroutine
from starlette.concurrency import run_in_threadpool

from fastapi.routing import APIRoute
from fastapi import Request, Response
from fastapi.exceptions import RequestValidationError

from app.pipeline.auth.current import current

from app.errors.api import ApiError


class ValidationRoute(APIRoute):
    """Keep malformed request input and internal validation details out of public errors."""

    def get_route_handler(self) -> Callable[[Request], Coroutine[Any, Any, Response]]:
        handler = super().get_route_handler()

        async def validate(request: Request) -> Response:
            try:
                return await handler(request)
            except RequestValidationError:
                raise ApiError("Invalid request input",
                               "UNPROCESSABLE_ENTITY") from None

        return validate


class AskRoute(ValidationRoute):
    """Authenticate exactly once before path, JSON or query validation disclosure."""

    def get_route_handler(self) -> Callable[[Request], Coroutine[Any, Any, Response]]:
        """Capture identity before FastAPI parses the untrusted Ask request."""
        handler = super().get_route_handler()

        async def authenticated(request: Request) -> Response:
            request.state.ask_user = await run_in_threadpool(current, request)

            return await handler(request)

        return authenticated
