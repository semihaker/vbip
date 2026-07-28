"""
FastAPI router aggregator.

Collects all route modules and registers them under the
``/api/v1`` prefix.
"""

from __future__ import annotations

from fastapi import APIRouter

from app.api.routes import analytics, health, risk, video

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(health.router, tags=["Health"])
api_router.include_router(video.router, tags=["Video"])
api_router.include_router(analytics.router, tags=["Analytics"])
api_router.include_router(risk.router, tags=["Risk"])
