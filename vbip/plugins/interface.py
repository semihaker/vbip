"""
Plugin Interface definition.

All domain plugins must implement this ABC to be loaded by the platform.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from vbip.platform.event_registry import EventRegistry
    from vbip.platform.feature_registry import FeatureRegistry


class PluginInterface(ABC):
    """
    Abstract base class for all VBIP Domain Plugins.
    """

    @property
    @abstractmethod
    def plugin_id(self) -> str:
        """Unique identifier for the plugin (e.g., 'retail', 'factory')."""
        pass

    @property
    @abstractmethod
    def version(self) -> str:
        """Version string of the plugin."""
        pass

    @abstractmethod
    def initialize(self) -> None:
        """
        Called once when the plugin is loaded.
        Use this to load any domain-specific models or static resources.
        """
        pass

    @abstractmethod
    def register_events(self, registry: EventRegistry) -> None:
        """
        Register domain-specific events (e.g., 'loitering', 'forklift_speeding').
        """
        pass

    @abstractmethod
    def register_features(self, registry: FeatureRegistry) -> None:
        """
        Register custom features tracked by this plugin.
        """
        pass

    @abstractmethod
    def shutdown(self) -> None:
        """
        Called when the system is shutting down or the plugin is being unloaded.
        Free resources here.
        """
        pass
