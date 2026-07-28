"""
FastAPI middleware.

Provides:
    - Request logging
    - CORS configuration
    - Request timing
    - Error handling
"""

from __future__ import annotations

import time

from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger

from app.core.settings import Settings


def setup_middleware(app: FastAPI, settings: Settings) -> None:
    """Register all middleware on the FastAPI application."""

    # CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.api.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Request timing and logging
    @app.middleware("http")
    async def log_requests(request: Request, call_next) -> Response:
        start = time.perf_counter()
        response: Response = await call_next(request)
        elapsed_ms = (time.perf_counter() - start) * 1000

        logger.info(
            "{} {} → {} ({:.1f}ms)",
            request.method,
            request.url.path,
            response.status_code,
            elapsed_ms,
        )
        response.headers["X-Process-Time-Ms"] = f"{elapsed_ms:.1f}"
        return response

    # TODO: [Part 2] Add rate limiting middleware
    # TODO: [Part 2] Add request ID middleware
