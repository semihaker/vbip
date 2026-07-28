"""
Olay Dağıtıcısı (Event Dispatcher).

Tespit edilen CoreEvent nesnelerini (kural motorundan veya bölge yöneticisinden gelen)
ilgililere (örn. veri tabanı, socket sunucusu, webhook'lar) güvenli şekilde ileten
Thread-Safe Event Bus (Olay Otobüsü) implementasyonu.
"""

from __future__ import annotations

import queue
import threading
from typing import Callable, Dict, List

from loguru import logger

from vbip.feature_store.schemas import CoreEvent


class EventDispatcher:
    """
    Sistem içindeki olayların asenkron dağıtımını sağlayan sınıf.
    """

    def __init__(self, max_queue_size: int = 1000) -> None:
        self.subscribers: Dict[str, List[Callable[[CoreEvent], None]]] = {}
        self.event_queue: queue.Queue = queue.Queue(maxsize=max_queue_size)
        self._stop_event = threading.Event()
        self._lock = threading.RLock()
        self._worker_thread = threading.Thread(target=self._process_queue, daemon=True)
        logger.debug(f"EventDispatcher başlatıldı (Max kuyruk: {max_queue_size}).")

    def start(self) -> None:
        """Asenkron olay işleyici iş parçacığını (thread) başlatır."""
        self._stop_event.clear()
        if not self._worker_thread.is_alive():
            self._worker_thread.start()
            logger.info("EventDispatcher worker thread başlatıldı.")

    def stop(self) -> None:
        """İş parçacığını güvenli şekilde durdurur."""
        self._stop_event.set()
        if self._worker_thread.is_alive():
            self._worker_thread.join(timeout=2.0)
        logger.info("EventDispatcher durduruldu.")

    def subscribe(self, event_id: str, callback: Callable[[CoreEvent], None]) -> None:
        """
        Belirli bir olay ID'sine (veya tüm olaylar için '*') abone olur.
        """
        with self._lock:
            if event_id not in self.subscribers:
                self.subscribers[event_id] = []
            self.subscribers[event_id].append(callback)
            logger.debug(f"Yeni abone: '{event_id}' olayına bağlandı.")

    def publish(self, event: CoreEvent) -> None:
        """
        Bir olayı kuyruğa ekler. Kuyruk doluysa olay düşürülür (drop)
        ve sistemin bloke olması (blocking) engellenir.
        """
        try:
            self.event_queue.put_nowait(event)
        except queue.Full:
            logger.warning(f"Event kuyruğu dolu! Olay düşürüldü: {event.event_id}")

    def _process_queue(self) -> None:
        """
        Kuyruktaki olayları okuyup ilgili abonelere (callback) ileten sonsuz döngü.
        """
        while not self._stop_event.is_set():
            try:
                # 0.1 saniye timeout ile bloke olarak kuyruğu bekle
                event: CoreEvent = self.event_queue.get(timeout=0.1)
                self._dispatch_to_subscribers(event)
                self.event_queue.task_done()
            except queue.Empty:
                continue
            except Exception as e:
                logger.error(f"Olay işlenirken beklenmedik hata: {e}")

    def _dispatch_to_subscribers(self, event: CoreEvent) -> None:
        """Olayı wildcard ('*') ve spesifik event_id abonelerine dağıtır."""
        callbacks = []
        
        with self._lock:
            # Tüm olayları dinleyen aboneler
            if "*" in self.subscribers:
                callbacks.extend(self.subscribers["*"])
            
            # Sadece bu spesifik olayı dinleyen aboneler
            if event.event_id in self.subscribers:
                callbacks.extend(self.subscribers[event.event_id])
                
        for callback in callbacks:
            try:
                callback(event)
            except Exception as e:
                logger.error(f"Callback '{callback.__name__}' çalıştırılırken hata: {e}")
