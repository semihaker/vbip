"""
Risk assessment domain model.

Represents the output of the risk scoring engine.

IMPORTANT:
    Risk levels are behavioral observations, NOT legal conclusions.
    Final decisions always belong to human operators.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone

from app.core.constants import RiskLevel


@dataclass(slots=True)
class RiskFactor:
    """
    A single contributing factor to a risk score.

    Attributes:
        name: Factor name (e.g., ``pose_anomaly``).
        score: Contribution in ``[0, 1]``.
        weight: Configured weight for this factor.
        details: Human-readable explanation.
    """

    name: str
    score: float
    weight: float
    details: str = ""


@dataclass(slots=True)
class RiskAssessment:
    """
    Complete risk assessment for a single tracked person.

    Attributes:
        track_id: The associated track ID.
        risk_level: The computed risk level (Normal / Low / Medium / High).
        overall_score: Aggregate risk score in ``[0, 1]``.
        factors: Individual contributing risk factors.
        frame_index: Frame at which the assessment was computed.
        timestamp: UTC wall-clock time of the assessment.
        events_considered: Number of behavior events considered.
        explanation: Human-readable summary for operators.
    """

    track_id: int
    risk_level: RiskLevel = RiskLevel.NORMAL
    overall_score: float = 0.0
    factors: list[RiskFactor] = field(default_factory=list)
    frame_index: int = 0
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    events_considered: int = 0
    explanation: str = ""

    @property
    def is_elevated(self) -> bool:
        """Return ``True`` if risk is above Normal."""
        return self.risk_level != RiskLevel.NORMAL
