"""
Internal event bus (publish / subscribe).

Decouples modules so that, for example, the risk engine can react
to behavior events without a direct import dependency.
"""

from __future__ import annotations

import threading
from collections import defaultdict
from typing import Any, Callable

from loguru import logger

from app.core.interfaces import IEventBus


class EventBus(IEventBus):
    """
    Thread-safe in-process event bus.

    Usage::

        bus = EventBus()
        bus.subscribe("behavior.detected", my_handler)
        bus.publish("behavior.detected", event_data)
    """

    def __init__(self) -> None:
        self._handlers: dict[str, list[Callable]] = defaultdict(list)
        self._lock = threading.Lock()
        logger.debug("EventBus initialised.")

    def subscribe(self, event_type: str, handler: Callable) -> None:
        """Subscribe a handler to an event type."""
        with self._lock:
            self._handlers[event_type].append(handler)
        logger.debug(
            "Subscribed {} to '{}'.",
            handler.__qualname__,
            event_type,
        )

    def publish(self, event_type: str, data: Any) -> None:
        """Publish an event to all subscribed handlers."""
        with self._lock:
            handlers = list(self._handlers.get(event_type, []))

        if not handlers:
            return

        for handler in handlers:
            try:
                handler(data)
            except Exception as exc:
                logger.error(
                    "Handler {} failed for event '{}': {}",
                    handler.__qualname__,
                    event_type,
                    exc,
                )

    def unsubscribe(self, event_type: str, handler: Callable) -> None:
        """Unsubscribe a handler from an event type."""
        with self._lock:
            handlers = self._handlers.get(event_type, [])
            if handler in handlers:
                handlers.remove(handler)
                logger.debug(
                    "Unsubscribed {} from '{}'.",
                    handler.__qualname__,
                    event_type,
                )

    def clear(self) -> None:
        """Remove all subscriptions."""
        with self._lock:
            self._handlers.clear()
        logger.debug("EventBus cleared.")

    @property
    def event_types(self) -> list[str]:
        """Return all registered event types."""
        with self._lock:
            return list(self._handlers.keys())
