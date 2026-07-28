"""
Sağlık ve Hazırlık (Health & Readiness) uç noktaları.
"""

from __future__ import annotations

from datetime import datetime, timezone

from fastapi import APIRouter
from pydantic import BaseModel

from vbip.app import __version__

router = APIRouter()


class HealthResponse(BaseModel):
    """Sistem sağlık durumu şeması."""
    status: str
    version: str
    timestamp: str
    uptime_seconds: float = 0.0


@router.get(
    "/health",
    response_model=HealthResponse,
    summary="Sağlık Kontrolü",
    description="Servisin çalışıp çalışmadığını döndürür.",
)
async def health_check() -> HealthResponse:
    """Servis sağlık durumunu döndürür."""
    return HealthResponse(
        status="healthy",
        version=__version__,
        timestamp=datetime.now(timezone.utc).isoformat(),
    )


@router.get(
    "/ready",
    summary="Hazırlık Kontrolü",
    description="Yapay zeka modellerinin ve eklentilerin yüklenip yüklenmediğini döndürür.",
)
async def readiness_check() -> dict[str, bool]:
    """Sistemin yük kabul etmeye hazır olup olmadığını döndürür."""
    # Üretim ortamında: PluginRegistry ve Model yükleme durumları kontrol edilmelidir
    return {"ready": True}
