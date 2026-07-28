"""
Dependency Injection container.

Uses a simple registry-based pattern.  Each module registers its
implementation against its interface, and consumers resolve via the
container at runtime.  This keeps every module decoupled and testable.
"""

from __future__ import annotations

from typing import Any, TypeVar

from loguru import logger

from app.core.settings import Settings

T = TypeVar("T")


class Container:
    """
    Simple DI container backed by a dictionary registry.

    Usage::

        container = Container(settings)
        container.register(IDetector, YoloDetector(settings.detection))
        detector = container.resolve(IDetector)
    """

    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._registry: dict[type, Any] = {}
        self._singletons: dict[type, Any] = {}
        logger.debug("DI container initialised.")

    # ── Registration ─────────────────────────

    def register(self, interface: type[T], implementation: T) -> None:
        """Register a concrete implementation for an interface."""
        self._registry[interface] = implementation
        logger.debug(
            "Registered {} -> {}",
            interface.__name__,
            type(implementation).__name__,
        )

    def register_singleton(self, interface: type[T], implementation: T) -> None:
        """Register a singleton implementation (cached forever)."""
        self._singletons[interface] = implementation
        logger.debug(
            "Registered singleton {} -> {}",
            interface.__name__,
            type(implementation).__name__,
        )

    def register_factory(self, interface: type[T], factory: Any) -> None:
        """Register a factory callable that creates the implementation."""
        self._registry[interface] = factory
        logger.debug(
            "Registered factory for {}",
            interface.__name__,
        )

    # ── Resolution ───────────────────────────

    def resolve(self, interface: type[T]) -> T:
        """
        Resolve an implementation for the given interface.

        Raises ``KeyError`` if the interface has not been registered.
        """
        # Singletons first
        if interface in self._singletons:
            return self._singletons[interface]

        if interface not in self._registry:
            msg = f"No implementation registered for {interface.__name__}"
            raise KeyError(msg)

        impl = self._registry[interface]

        # If it's a callable factory, invoke it
        if callable(impl) and not isinstance(impl, type):
            instance = impl()
            self._singletons[interface] = instance
            return instance

        return impl

    def has(self, interface: type) -> bool:
        """Return ``True`` if an implementation is registered."""
        return interface in self._registry or interface in self._singletons

    # ── Lifecycle ────────────────────────────

    def wire(self) -> None:
        """
        Wire all registered components.

        Called during application startup.  This is the hook where
        cross-cutting concerns (e.g., event bus subscriptions) are
        resolved.
        """
        # TODO: [Part 2] Wire event bus subscriptions
        # TODO: [Part 2] Wire pipeline dependencies
        logger.info(
            "Container wired — {} registrations, {} singletons.",
            len(self._registry),
            len(self._singletons),
        )

    def reset(self) -> None:
        """Clear all registrations (used in tests)."""
        self._registry.clear()
        self._singletons.clear()
        logger.debug("DI container reset.")

    @property
    def settings(self) -> Settings:
        """Access the application settings."""
        return self._settings
