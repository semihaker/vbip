"""
Domain Plugin Registry.

Manages the dynamic discovery, loading, and lifecycle of domain plugins.
"""

from __future__ import annotations

import importlib
import inspect
import threading
from typing import TYPE_CHECKING, Type

from loguru import logger

if TYPE_CHECKING:
    from vbip.plugins.interface import PluginInterface


class DomainRegistry:
    """
    Thread-safe registry for managing domain plugins.
    """

    def __init__(self) -> None:
        self._plugins: dict[str, PluginInterface] = {}
        self._lock = threading.RLock()
        logger.debug("DomainRegistry initialized.")

    def load_plugin(self, module_path: str) -> bool:
        """
        Dynamically load a plugin from a Python module path.
        
        Args:
            module_path: E.g., 'vbip.plugins.retail'
        """
        with self._lock:
            try:
                # Import the module
                module = importlib.import_module(module_path)
                
                # Find the class implementing PluginInterface
                from vbip.plugins.interface import PluginInterface
                
                plugin_classes = []
                for name, obj in inspect.getmembers(module, inspect.isclass):
                    # It must subclass PluginInterface but not be PluginInterface itself
                    if issubclass(obj, PluginInterface) and obj is not PluginInterface:
                        plugin_classes.append(obj)
                
                if not plugin_classes:
                    logger.warning(f"No PluginInterface implementation found in {module_path}")
                    return False
                    
                if len(plugin_classes) > 1:
                    logger.warning(f"Multiple PluginInterface implementations in {module_path}. Using {plugin_classes[0].__name__}")
                
                plugin_cls: Type[PluginInterface] = plugin_classes[0]
                plugin_instance = plugin_cls()
                plugin_id = plugin_instance.plugin_id
                
                if plugin_id in self._plugins:
                    logger.warning(f"Plugin {plugin_id} is already loaded. Replacing.")
                
                self._plugins[plugin_id] = plugin_instance
                logger.info(f"Loaded plugin: {plugin_id} v{plugin_instance.version} from {module_path}")
                return True
                
            except ImportError as exc:
                logger.error(f"Failed to load plugin {module_path}: {exc}")
                return False

    def initialize_all(self, event_registry, feature_registry) -> None:
        """Initialize all loaded plugins and register their components."""
        with self._lock:
            for pid, plugin in self._plugins.items():
                logger.info(f"Initializing plugin: {pid}")
                plugin.initialize()
                plugin.register_events(event_registry)
                plugin.register_features(feature_registry)
                # Note: register_zones would likely interact with a spatial registry or database

    def shutdown_all(self) -> None:
        """Shutdown all loaded plugins."""
        with self._lock:
            for pid, plugin in self._plugins.items():
                logger.info(f"Shutting down plugin: {pid}")
                try:
                    plugin.shutdown()
                except Exception as exc:
                    logger.error(f"Error shutting down plugin {pid}: {exc}")
            self._plugins.clear()

    @property
    def loaded_plugins(self) -> list[str]:
        """Return list of loaded plugin IDs."""
        with self._lock:
            return list(self._plugins.keys())

    def get_plugin(self, plugin_id: str) -> PluginInterface | None:
        """Retrieve a specific plugin by ID."""
        with self._lock:
            return self._plugins.get(plugin_id)
