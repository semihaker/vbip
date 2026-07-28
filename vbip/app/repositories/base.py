"""
Base repository with shared CRUD logic.

Concrete repositories inherit from ``BaseRepository`` and can override
or extend any method.
"""

from __future__ import annotations

from typing import Generic, TypeVar

from loguru import logger
from sqlalchemy.orm import Session

from app.core.exceptions import DatabaseError

T = TypeVar("T")


class BaseRepository(Generic[T]):
    """
    Generic SQLAlchemy repository providing CRUD operations.

    Subclasses specify ``model_class`` to bind to a concrete ORM model.
    """

    model_class: type[T]

    def __init__(self, session: Session) -> None:
        self._session = session

    def add(self, entity: T) -> T:
        """Persist a new entity."""
        try:
            self._session.add(entity)
            self._session.flush()
            logger.debug("Added {} with id={}", type(entity).__name__, getattr(entity, "id", "?"))
            return entity
        except Exception as exc:
            logger.error("Failed to add {}: {}", type(entity).__name__, exc)
            raise DatabaseError(f"Add failed: {exc}") from exc

    def get_by_id(self, entity_id: int) -> T | None:
        """Retrieve an entity by primary key."""
        try:
            return self._session.get(self.model_class, entity_id)
        except Exception as exc:
            logger.error("Failed to get {} by id={}: {}", self.model_class.__name__, entity_id, exc)
            raise DatabaseError(f"Get failed: {exc}") from exc

    def get_all(self, limit: int = 100, offset: int = 0) -> list[T]:
        """Retrieve a paginated list of entities."""
        try:
            return (
                self._session.query(self.model_class)
                .offset(offset)
                .limit(limit)
                .all()
            )
        except Exception as exc:
            logger.error("Failed to get all {}: {}", self.model_class.__name__, exc)
            raise DatabaseError(f"Get all failed: {exc}") from exc

    def update(self, entity: T) -> T:
        """Update an existing entity."""
        try:
            merged = self._session.merge(entity)
            self._session.flush()
            return merged
        except Exception as exc:
            logger.error("Failed to update {}: {}", type(entity).__name__, exc)
            raise DatabaseError(f"Update failed: {exc}") from exc

    def delete(self, entity_id: int) -> bool:
        """Delete an entity by primary key."""
        try:
            entity = self.get_by_id(entity_id)
            if entity is None:
                return False
            self._session.delete(entity)
            self._session.flush()
            return True
        except Exception as exc:
            logger.error("Failed to delete {} id={}: {}", self.model_class.__name__, entity_id, exc)
            raise DatabaseError(f"Delete failed: {exc}") from exc

    def count(self) -> int:
        """Return total entity count."""
        try:
            return self._session.query(self.model_class).count()
        except Exception as exc:
            logger.error("Failed to count {}: {}", self.model_class.__name__, exc)
            raise DatabaseError(f"Count failed: {exc}") from exc
