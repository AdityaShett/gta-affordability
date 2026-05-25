# Custom exception classes and handlers for our application.
# We define our own exceptions so we can raise meaningful errors
# and have them automatically converted to proper HTTP responses.
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


class NotFoundError(Exception):
    """Raised when a requested resource doesn't exist."""
    pass


class ValidationError(Exception):
    """Raised when business logic validation fails (not Pydantic validation)."""
    pass


class UnauthorizedError(Exception):
    """Raised when an action requires authentication."""
    pass


def register_exception_handlers(app: FastAPI) -> None:
    """
    Registers exception handlers with the FastAPI app.
    When code anywhere in the app raises NotFoundError,
    FastAPI intercepts it and returns a 404 JSON response
    instead of crashing with a 500 error.
    """

    @app.exception_handler(NotFoundError)
    async def not_found_handler(request: Request, exc: NotFoundError):
        return JSONResponse(
            status_code=404,
            content={"detail": str(exc), "type": "not_found"}
        )

    @app.exception_handler(ValidationError)
    async def validation_handler(request: Request, exc: ValidationError):
        return JSONResponse(
            status_code=422,
            content={"detail": str(exc), "type": "validation_error"}
        )

    @app.exception_handler(UnauthorizedError)
    async def unauthorized_handler(request: Request, exc: UnauthorizedError):
        return JSONResponse(
            status_code=401,
            content={"detail": str(exc), "type": "unauthorized"}
        )