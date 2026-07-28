"""
Risk repository.

Provides persistence operations for risk score records.
"""

from __future__ import annotations

from sqlalchemy import desc
from sqlalchemy.orm import Session

from app.models.db.risk_score import RiskScoreRecord
from app.repositories.base import BaseRepository


class RiskRepository(BaseRepository[RiskScoreRecord]):
    """Repository for ``RiskScoreRecord`` entities."""

    model_class = RiskScoreRecord

    def __init__(self, session: Session) -> None:
        super().__init__(session)

    def get_by_track_id(self, track_id: int, limit: int = 100) -> list[RiskScoreRecord]:
        """Retrieve risk scores for a specific track."""
        return (
            self._session.query(RiskScoreRecord)
            .filter(RiskScoreRecord.track_id == track_id)
            .order_by(desc(RiskScoreRecord.timestamp))
            .limit(limit)
            .all()
        )

    def get_latest_by_track(self, track_id: int) -> RiskScoreRecord | None:
        """Retrieve the most recent risk score for a track."""
        return (
            self._session.query(RiskScoreRecord)
            .filter(RiskScoreRecord.track_id == track_id)
            .order_by(desc(RiskScoreRecord.timestamp))
            .first()
        )

    def get_by_risk_level(self, risk_level: str, limit: int = 100) -> list[RiskScoreRecord]:
        """Retrieve risk scores of a specific level."""
        return (
            self._session.query(RiskScoreRecord)
            .filter(RiskScoreRecord.risk_level == risk_level)
            .order_by(desc(RiskScoreRecord.timestamp))
            .limit(limit)
            .all()
        )

    def get_elevated_risks(self, limit: int = 50) -> list[RiskScoreRecord]:
        """Retrieve all non-Normal risk scores."""
        return (
            self._session.query(RiskScoreRecord)
            .filter(RiskScoreRecord.risk_level != "Normal")
            .order_by(desc(RiskScoreRecord.overall_score))
            .limit(limit)
            .all()
        )
