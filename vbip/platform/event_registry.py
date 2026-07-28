"""
Event Registry.

Thread-safe registry for mapping event IDs, priorities, categories, and risk weights.
"""

from __future__ import annotations

import threading

from loguru import logger

from vbip.platform.metadata import EventDefinition


class EventRegistry:
    """
    Central registry for all behavioral event definitions.
    
    Plugins register their domain-specific events here so the core risk engine
    and feature store know how to process and weight them.
    """

    def __init__(self) -> None:
        self._events: dict[str, EventDefinition] = {}
        self._lock = threading.RLock()
        logger.debug("EventRegistry initialized.")

    def register(self, definition: EventDefinition) -> None:
        """Register a new event definition."""
        with self._lock:
            if definition.event_id in self._events:
                logger.warning(
                    f"Overwriting existing event definition for '{definition.event_id}' "
                    f"(previous source: {self._events[definition.event_id].plugin_source})"
                )
            self._events[definition.event_id] = definition
            logger.debug(f"Registered event '{definition.event_id}' from plugin '{definition.plugin_source}'")

    def get(self, event_id: str) -> EventDefinition | None:
        """Retrieve an event definition by its ID."""
        with self._lock:
            return self._events.get(event_id)

    def get_all(self) -> list[EventDefinition]:
        """Retrieve all registered event definitions."""
        with self._lock:
            return list(self._events.values())

    def get_by_category(self, category: str) -> list[EventDefinition]:
        """Retrieve event definitions by category."""
        with self._lock:
            return [e for e in self._events.values() if e.category == category]
            
    def get_by_plugin(self, plugin_id: str) -> list[EventDefinition]:
        """Retrieve event definitions registered by a specific plugin."""
        with self._lock:
            return [e for e in self._events.values() if e.plugin_source == plugin_id]

    def clear(self) -> None:
        """Clear all registered events."""
        with self._lock:
            self._events.clear()
        logger.debug("EventRegistry cleared.")
