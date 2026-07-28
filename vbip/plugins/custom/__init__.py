"""
Custom Domain Plugin Template.

Copy this plugin and modify it to create custom logic for a new domain.
"""

from __future__ import annotations

from loguru import logger

from vbip.plugins.interface import PluginInterface


class CustomPlugin(PluginInterface):
    """Template for custom domain plugins."""

    @property
    def plugin_id(self) -> str:
        return "custom"

    @property
    def version(self) -> str:
        return "0.1.0"

    def initialize(self) -> None:
        logger.info(f"Initializing {self.plugin_id} plugin v{self.version}")

    def register_events(self, registry) -> None:
        # Define custom events here
        pass

    def register_features(self, registry) -> None:
        # Define custom features here
        pass

    def shutdown(self) -> None:
        logger.info(f"Shutting down {self.plugin_id} plugin.")
