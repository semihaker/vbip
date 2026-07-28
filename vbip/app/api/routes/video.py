"""
Video Boru Hattı (Pipeline) uç noktaları.
"""

from __future__ import annotations

from fastapi import APIRouter, WebSocket
from pydantic import BaseModel

from vbip.app.api.websocket import websocket_manager

router = APIRouter(prefix="/video")


class VideoSourceRequest(BaseModel):
    """Video kaynağı başlatma isteği."""
    source: str
    target_fps: float | None = None


class VideoStatusResponse(BaseModel):
    """Video hattı durum yanıtı."""
    is_running: bool
    source: str
    current_fps: float


@router.get(
    "/status",
    response_model=VideoStatusResponse,
    summary="Boru Hattı Durumu",
)
async def get_video_status() -> VideoStatusResponse:
    """Mevcut video işleme hattının durumunu döndürür."""
    # Üretim ortamında gerçek PipelineManager durumunu döndürecek
    return VideoStatusResponse(
        is_running=False,
        source="none",
        current_fps=0.0,
    )


@router.post(
    "/start",
    summary="Boru Hattını Başlat",
)
async def start_pipeline(request: VideoSourceRequest) -> dict[str, str]:
    """Belirtilen kaynaktan video işlemeyi başlatır."""
    return {"status": "Başlatma isteği alındı", "source": request.source}


@router.post(
    "/stop",
    summary="Boru Hattını Durdur",
)
async def stop_pipeline() -> dict[str, str]:
    """Video işleme hattını güvenli şekilde durdurur."""
    return {"status": "Durdurma isteği alındı"}


@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """
    Canlı veri yayını için WebSocket bağlantı noktası.
    İstemciler bu adrese bağlanarak gerçek zamanlı olayları alabilir.
    """
    await websocket_manager.connect(websocket)
    try:
        while True:
            # İstemciden gelen mesajları al (şimdilik sadece bağlantıyı açık tutmak için)
            data = await websocket.receive_text()
            if data == "ping":
                await websocket.send_text("pong")
    except Exception:
        websocket_manager.disconnect(websocket)
