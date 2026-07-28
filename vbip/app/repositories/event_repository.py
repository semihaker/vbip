"""
Event repository.

Provides persistence operations for behavioral event records.
"""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import desc
from sqlalchemy.orm import Session

from app.models.db.event import EventRecord
from app.repositories.base import BaseRepository


class EventRepository(BaseRepository[EventRecord]):
    """Repository for ``EventRecord`` entities."""

    model_class = EventRecord

    def __init__(self, session: Session) -> None:
        super().__init__(session)

    def get_by_track_id(self, track_id: int, limit: int = 100) -> list[EventRecord]:
        """Retrieve events for a specific track."""
        return (
            self._session.query(EventRecord)
            .filter(EventRecord.track_id == track_id)
            .order_by(desc(EventRecord.timestamp))
            .limit(limit)
            .all()
        )

    def get_by_session(self, session_id: str, limit: int = 1000) -> list[EventRecord]:
        """Retrieve events for a specific analysis session."""
        return (
            self._session.query(EventRecord)
            .filter(EventRecord.session_id == session_id)
            .order_by(EventRecord.frame_index)
            .limit(limit)
            .all()
        )

    def get_by_type(self, event_type: str, limit: int = 100) -> list[EventRecord]:
        """Retrieve events of a specific type."""
        return (
            self._session.query(EventRecord)
            .filter(EventRecord.event_type == event_type)
            .order_by(desc(EventRecord.timestamp))
            .limit(limit)
            .all()
        )

    def get_by_time_range(
        self,
        start: datetime,
        end: datetime,
        limit: int = 1000,
    ) -> list[EventRecord]:
        """Retrieve events within a time range."""
        return (
            self._session.query(EventRecord)
            .filter(EventRecord.timestamp >= start, EventRecord.timestamp <= end)
            .order_by(EventRecord.timestamp)
            .limit(limit)
            .all()
        )
