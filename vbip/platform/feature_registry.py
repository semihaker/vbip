"""
Feature Registry.

Thread-safe registry tracking available visual and behavioral features.
"""

from __future__ import annotations

import threading

from loguru import logger

from vbip.platform.metadata import FeatureDefinition


class FeatureRegistry:
    """
    Central registry for all feature definitions.
    
    Plugins register their custom features (e.g., specific pose angles, 
    interaction metrics) so the Feature Store knows the expected schemas.
    """

    def __init__(self) -> None:
        self._features: dict[str, FeatureDefinition] = {}
        self._lock = threading.RLock()
        logger.debug("FeatureRegistry initialized.")

    def register(self, definition: FeatureDefinition) -> None:
        """Register a new feature definition."""
        with self._lock:
            if definition.feature_id in self._features:
                logger.warning(
                    f"Overwriting existing feature definition for '{definition.feature_id}' "
                    f"(previous source: {self._features[definition.feature_id].plugin_source})"
                )
            self._features[definition.feature_id] = definition
            logger.debug(f"Registered feature '{definition.feature_id}' from plugin '{definition.plugin_source}'")

    def get(self, feature_id: str) -> FeatureDefinition | None:
        """Retrieve a feature definition by its ID."""
        with self._lock:
            return self._features.get(feature_id)

    def get_all(self) -> list[FeatureDefinition]:
        """Retrieve all registered feature definitions."""
        with self._lock:
            return list(self._features.values())

    def get_by_category(self, category: str) -> list[FeatureDefinition]:
        """Retrieve feature definitions by category."""
        with self._lock:
            return [f for f in self._features.values() if f.category == category]
            
    def get_by_plugin(self, plugin_id: str) -> list[FeatureDefinition]:
        """Retrieve feature definitions registered by a specific plugin."""
        with self._lock:
            return [f for f in self._features.values() if f.plugin_source == plugin_id]

    def clear(self) -> None:
        """Clear all registered features."""
        with self._lock:
            self._features.clear()
        logger.debug("FeatureRegistry cleared.")
