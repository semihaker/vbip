"""
FastAPI dependency injection.

Provides dependency functions for route handlers to access services,
repositories, and the database session.
"""

from __future__ import annotations

from typing import Generator

from fastapi import Depends, Header, HTTPException, status
from loguru import logger

from app.core.settings import Settings, get_settings


def get_current_settings() -> Settings:
    """Provide the application settings as a dependency."""
    return get_settings()


async def verify_api_key(
    x_api_key: str = Header(..., alias="X-API-Key"),
    settings: Settings = Depends(get_current_settings),
) -> str:
    """
    Verify the API key from the request header.

    Raises ``HTTPException(403)`` on mismatch.
    """
    if x_api_key != settings.api.api_key:
        logger.warning("Invalid API key attempt.")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid API key.",
        )
    return x_api_key


# TODO: [Part 2] Add database session dependency
# TODO: [Part 2] Add service dependencies (detection, tracking, etc.)
# TODO: [Part 2] Add rate limiting dependency
