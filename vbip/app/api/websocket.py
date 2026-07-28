"""
WebSocket Sunucusu.

İstemcilere (dashboard, dış sistemler) canlı video karesi metadatasını,
takip edilen nesneleri ve yüksek riskli olayları asenkron olarak yayınlar.
"""

from __future__ import annotations

import asyncio
from typing import List

from fastapi import WebSocket, WebSocketDisconnect
from loguru import logger

from vbip.feature_store.schemas import CoreEvent


class ConnectionManager:
    """Aktif WebSocket bağlantılarını yönetir."""
    
    def __init__(self) -> None:
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket) -> None:
        """Yeni bir bağlantı kabul eder."""
        await websocket.accept()
        self.active_connections.append(websocket)
        logger.debug(f"Yeni WebSocket bağlantısı. Toplam: {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket) -> None:
        """Kopan bağlantıyı listeden çıkarır."""
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
            logger.debug(f"WebSocket bağlantısı koptu. Kalan: {len(self.active_connections)}")

    async def broadcast(self, message: dict) -> None:
        """Mesajı tüm aktif istemcilere gönderir."""
        # Bağlantıların kopyası üzerinden iterasyon yap (hata durumunda listeyi değiştirebilmek için)
        for connection in list(self.active_connections):
            try:
                await connection.send_json(message)
            except WebSocketDisconnect:
                self.disconnect(connection)
            except Exception as e:
                logger.error(f"WebSocket yayın hatası: {e}")
                self.disconnect(connection)

# Global bağlantı yöneticisi
websocket_manager = ConnectionManager()

async def broadcast_event_handler(event: CoreEvent) -> None:
    """
    EventDispatcher (Olay Otobüsü) tarafından çağrılacak asenkron handler.
    Bu fonksiyon bir asenkron kuyruk aracılığıyla veya doğrudan olayları
    WebSocket'e basmak için kullanılabilir. 
    Not: EventDispatcher senkron olduğu için, bu fonksiyonu senkron
    kod bloğundan asyncio.run_coroutine_threadsafe ile çağırmak gerekebilir.
    """
    payload = {
        "type": "event",
        "data": event.model_dump()
    }
    await websocket_manager.broadcast(payload)
