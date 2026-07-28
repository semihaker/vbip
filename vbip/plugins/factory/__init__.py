"""
Factory Domain Plugin.

Implements rules for:
- PPE Compliance (Hard hats, vests)
- Forklift Proximity
- Restricted Zone Violations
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


class FactoryPlugin(PluginInterface):
    """Factory and Manufacturing Domain logic."""

    @property
    def plugin_id(self) -> str:
        return "factory"

    @property
    def version(self) -> str:
        return "1.0.0"

    def initialize(self) -> None:
        logger.info(f"Initializing {self.plugin_id} plugin v{self.version}")

    def register_events(self, registry) -> None:
        registry.register(
            EventDefinition(
                event_id="factory.missing_ppe",
                name="Missing PPE",
                description="Person detected without required Personal Protective Equipment.",
                category=EventCategory.SAFETY,
                priority=EventPriority.HIGH,
                base_risk_weight=0.8,
                plugin_source=self.plugin_id,
            )
        )

    def register_features(self, registry) -> None:
        registry.register(
            FeatureDefinition(
                feature_id="factory.has_hard_hat",
                name="Has Hard Hat",
                description="Boolean feature indicating if a hard hat is detected.",
                category=FeatureCategory.VISUAL,
                dtype="bool",
                plugin_source=self.plugin_id,
            )
        )

    def shutdown(self) -> None:
        logger.info(f"Shutting down {self.plugin_id} plugin.")
