"""
SQLAlchemy ORM model for risk score records.
"""

from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import DateTime, Float, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class RiskScoreRecord(Base):
    """Persisted risk assessment record."""

    __tablename__ = "risk_scores"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    track_id: Mapped[int] = mapped_column(Integer, index=True, nullable=False)
    risk_level: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    overall_score: Mapped[float] = mapped_column(Float, nullable=False)
    frame_index: Mapped[int] = mapped_column(Integer, nullable=False)
    timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )
    session_id: Mapped[str] = mapped_column(String(64), index=True, nullable=True)
    events_considered: Mapped[int] = mapped_column(Integer, default=0)
    factors_json: Mapped[str] = mapped_column(Text, default="[]")
    explanation: Mapped[str] = mapped_column(Text, default="")

    def __repr__(self) -> str:
        return (
            f"<RiskScoreRecord(id={self.id}, track={self.track_id}, "
            f"level={self.risk_level}, score={self.overall_score:.2f})>"
        )
