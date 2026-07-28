"""
Analitik Özet ve İstatistik uç noktaları.
"""

from __future__ import annotations

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/analytics")


class AnalyticsResponse(BaseModel):
    """Analitik özet yanıt şeması."""
    total_frames_processed: int
    total_events: int
    active_tracks: int
    avg_fps: float


@router.get(
    "/summary",
    response_model=AnalyticsResponse,
    summary="Sistem İstatistikleri",
)
async def get_analytics_summary() -> AnalyticsResponse:
    """Platformun genel çalışma istatistiklerini döndürür."""
    # Üretim ortamında: Metrik toplayıcı servisten veriler çekilmelidir.
    return AnalyticsResponse(
        total_frames_processed=0,
        total_events=0,
        active_tracks=0,
        avg_fps=0.0,
    )
