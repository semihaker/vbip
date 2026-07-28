"""
Session repository.

Provides persistence operations for analysis session records.
"""

from __future__ import annotations

from sqlalchemy import desc
from sqlalchemy.orm import Session

from app.models.db.session import SessionRecord
from app.repositories.base import BaseRepository


class SessionRepository(BaseRepository[SessionRecord]):
    """Repository for ``SessionRecord`` entities."""

    model_class = SessionRecord

    def __init__(self, session: Session) -> None:
        super().__init__(session)

    def get_by_session_id(self, session_id: str) -> SessionRecord | None:
        """Retrieve a session by its unique session ID."""
        return (
            self._session.query(SessionRecord)
            .filter(SessionRecord.session_id == session_id)
            .first()
        )

    def get_active_sessions(self) -> list[SessionRecord]:
        """Retrieve all currently running sessions."""
        return (
            self._session.query(SessionRecord)
            .filter(SessionRecord.status == "running")
            .order_by(desc(SessionRecord.started_at))
            .all()
        )

    def get_recent(self, limit: int = 20) -> list[SessionRecord]:
        """Retrieve the most recent sessions."""
        return (
            self._session.query(SessionRecord)
            .order_by(desc(SessionRecord.started_at))
            .limit(limit)
            .all()
        )
