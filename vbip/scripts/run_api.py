"""
Run the FastAPI application.

Usage:
    python -m scripts.run_api
"""

from __future__ import annotations

import uvicorn
from fastapi import FastAPI
from loguru import logger

from app.api.middleware import setup_middleware
from app.api.router import api_router
from app.core.settings import get_settings
from app.utils.logging import setup_logging


def create_app() -> FastAPI:
    """Create and configure the FastAPI application instance."""
    settings = get_settings()
    setup_logging(settings)

    app = FastAPI(
        title=settings.app.name,
        version=settings.app.version,
        description="REST API for the AI Retail Behavior Analysis Platform",
        docs_url="/api/docs",
        redoc_url="/api/redoc",
    )

    setup_middleware(app, settings)
    app.include_router(api_router)

    return app


def main() -> None:
    """Run the Uvicorn server."""
    settings = get_settings()
    logger.info("Starting API server on {}:{}", settings.api.host, settings.api.port)

    uvicorn.run(
        "scripts.run_api:create_app",
        host=settings.api.host,
        port=settings.api.port,
        workers=settings.api.workers,
        reload=settings.api.reload,
        factory=True,
        log_config=None,  # Handled by Loguru interceptor
    )


if __name__ == "__main__":
    main()
