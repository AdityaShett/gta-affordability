# app/main.py

from contextlib import asynccontextmanager

import structlog
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware

from app.config import get_settings
from app.api.v1.router import api_router
from app.core.logging import configure_logging
from app.core.exceptions import register_exception_handlers
from app.db.session import engine


settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Startup and shutdown lifecycle events.
    """

    # ── Startup ─────────────────────────────────────────────
    configure_logging()

    logger = structlog.get_logger()
    logger.info(
        "application_started",
        app_name=settings.app_name,
        env=settings.app_env,
    )

    yield  # Application runs here

    # ── Shutdown ─────────────────────────────────────────────
    await engine.dispose()
    logger.info("application_stopped")


def create_app() -> FastAPI:
    """
    Application factory pattern (good for testing and scalability).
    """

    app = FastAPI(
        title="GTA Affordability API",
        description="Housing affordability intelligence for the Greater Toronto Area",
        version="1.0.0",
        openapi_url=f"{settings.api_v1_prefix}/openapi.json",
        docs_url=f"{settings.api_v1_prefix}/docs",
        lifespan=lifespan,
    )

    # ── CORS ────────────────────────────────────────────────
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:3000",
            "http://127.0.0.1:3000",
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # ── Compression ─────────────────────────────────────────
    app.add_middleware(GZipMiddleware, minimum_size=1000)

    # ── Exception handlers ──────────────────────────────────
    register_exception_handlers(app)

    # ── Routes ──────────────────────────────────────────────
    app.include_router(api_router, prefix=settings.api_v1_prefix)

    # ── Health check ────────────────────────────────────────
    @app.get("/health")
    async def health():
        return {
            "status": "ok",
            "env": settings.app_env,
            "app": settings.app_name,
        }

    return app


# Uvicorn entrypoint
app = create_app()