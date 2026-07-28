"""
Retail Domain Plugin.

Implements rules for:
- Loitering
- Rapid Movement
- Zone Violations
"""

from __future__ import annotations

from loguru import logger

from vbip.platform.metadata import (
    EventCategory,
    EventDefinition,
    EventPriority,
    FeatureCategory,
    FeatureDefinition,
)
from vbip.plugins.interface import PluginInterface


class RetailPlugin(PluginInterface):
    """
    Retail Domain logic implementation.
    """

    @property
    def plugin_id(self) -> str:
        return "retail"

    @property
    def version(self) -> str:
        return "1.0.0"

    def initialize(self) -> None:
        logger.info(f"Initializing {self.plugin_id} plugin v{self.version}")

    def register_events(self, registry) -> None:
        registry.register(
            EventDefinition(
                event_id="retail.loitering",
                name="Loitering",
                description="Person stationary in a zone for an extended period.",
                category=EventCategory.ANOMALY,
                priority=EventPriority.LOW,
                base_risk_weight=0.2,
                plugin_source=self.plugin_id,
            )
        )
        registry.register(
            EventDefinition(
                event_id="retail.rapid_movement",
                name="Rapid Movement",
                description="Sudden fast movement inside the store.",
                category=EventCategory.MOVEMENT,
                priority=EventPriority.MEDIUM,
                base_risk_weight=0.5,
                plugin_source=self.plugin_id,
            )
        )

    def register_features(self, registry) -> None:
        registry.register(
            FeatureDefinition(
                feature_id="retail.dwell_time",
                name="Dwell Time",
                description="Time spent in a specific zone.",
                category=FeatureCategory.TEMPORAL,
                dtype="float32",
                plugin_source=self.plugin_id,
            )
        )

    def shutdown(self) -> None:
        logger.info(f"Shutting down {self.plugin_id} plugin.")
