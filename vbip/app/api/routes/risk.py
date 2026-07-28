"""
Risk Değerlendirme uç noktaları.
"""

from __future__ import annotations

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/risk")


class RiskAssessmentResponse(BaseModel):
    """Hedef (Track) risk değerlendirme yanıt şeması."""
    track_id: str
    overall_score: float
    events_considered: int


@router.get(
    "/current",
    response_model=list[RiskAssessmentResponse],
    summary="Mevcut Aktif Riskler",
)
async def get_current_risks() -> list[RiskAssessmentResponse]:
    """Kameradaki aktif hedeflerin (track) mevcut risk skorlarını döndürür."""
    # Üretim ortamında: RiskEvaluator üzerinden aktif track riskleri çekilecek
    return []


@router.get(
    "/track/{track_id}",
    response_model=RiskAssessmentResponse | None,
    summary="Spesifik Hedef Riski",
)
async def get_track_risk(track_id: str) -> RiskAssessmentResponse | None:
    """Belirtilen track ID'ye ait güncel veya geçmiş risk durumunu döndürür."""
    return None
