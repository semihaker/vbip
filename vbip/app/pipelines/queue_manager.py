"""
Thread-safe queue manager for the video analysis pipeline.

Provides named queues for each pipeline stage with configurable
sizes and safe put/get operations.
"""

from __future__ import annotations

import queue
import threading
from dataclasses import dataclass, field
from typing import Any

from loguru import logger


@dataclass
class QueueStats:
    """Statistics for a single queue."""

    name: str
    size: int
    maxsize: int
    total_put: int = 0
    total_get: int = 0
    total_dropped: int = 0


class QueueManager:
    """
    Manages thread-safe queues for the pipeline stages.

    Queues:
        - ``frame`` — raw frames from video source
        - ``detection`` — detection results
        - ``tracking`` — tracking results
        - ``risk`` — risk assessment results
    """

    def __init__(self, maxsize: int = 256) -> None:
        self._maxsize = maxsize
        self._queues: dict[str, queue.Queue] = {}
        self._stats: dict[str, QueueStats] = {}
        self._lock = threading.Lock()

        # Create default pipeline queues
        for name in ("frame", "detection", "tracking", "risk"):
            self._create_queue(name)

        logger.info("QueueManager initialised with {} queues (maxsize={}).", len(self._queues), maxsize)

    def _create_queue(self, name: str) -> None:
        """Create a new named queue."""
        self._queues[name] = queue.Queue(maxsize=self._maxsize)
        self._stats[name] = QueueStats(name=name, size=0, maxsize=self._maxsize)

    def put(self, name: str, item: Any, block: bool = True, timeout: float | None = 1.0) -> bool:
        """
        Put an item into a named queue.

        Returns ``True`` on success, ``False`` if the queue is full and
        the item was dropped.
        """
        if name not in self._queues:
            logger.error("Queue '{}' does not exist.", name)
            return False

        try:
            self._queues[name].put(item, block=block, timeout=timeout)
            with self._lock:
                self._stats[name].total_put += 1
                self._stats[name].size = self._queues[name].qsize()
            return True
        except queue.Full:
            with self._lock:
                self._stats[name].total_dropped += 1
            logger.warning("Queue '{}' is full — item dropped.", name)
            return False

    def get(self, name: str, block: bool = True, timeout: float | None = 1.0) -> Any | None:
        """
        Get an item from a named queue.

        Returns ``None`` if the queue is empty after the timeout.
        """
        if name not in self._queues:
            logger.error("Queue '{}' does not exist.", name)
            return None

        try:
            item = self._queues[name].get(block=block, timeout=timeout)
            with self._lock:
                self._stats[name].total_get += 1
                self._stats[name].size = self._queues[name].qsize()
            return item
        except queue.Empty:
            return None

    def get_stats(self, name: str) -> QueueStats | None:
        """Return statistics for a named queue."""
        with self._lock:
            stats = self._stats.get(name)
            if stats is not None:
                stats.size = self._queues[name].qsize()
            return stats

    def get_all_stats(self) -> dict[str, QueueStats]:
        """Return statistics for all queues."""
        with self._lock:
            for name, q in self._queues.items():
                self._stats[name].size = q.qsize()
            return dict(self._stats)

    def clear(self, name: str) -> None:
        """Clear all items from a named queue."""
        if name in self._queues:
            while not self._queues[name].empty():
                try:
                    self._queues[name].get_nowait()
                except queue.Empty:
                    break
            logger.debug("Queue '{}' cleared.", name)

    def clear_all(self) -> None:
        """Clear all queues."""
        for name in self._queues:
            self.clear(name)
        logger.info("All queues cleared.")

    @property
    def queue_names(self) -> list[str]:
        """Return names of all registered queues."""
        return list(self._queues.keys())
