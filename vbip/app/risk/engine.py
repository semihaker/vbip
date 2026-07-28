"""
Risk scoring engine implementation.

Computes per-track risk scores from accumulated behavioral events
and produces a risk level classification.

IMPORTANT:
    Risk levels are behavioral observations:
        Normal / Low Risk / Medium Risk / High Risk
    They are NOT legal conclusions.
    Final decisions always belong to human operators.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from loguru import logger

from app.core.constants import RiskLevel
from app.core.interfaces import IRiskEngine
from app.models.domain.risk import RiskAssessment

if TYPE_CHECKING:
    from app.core.settings import RiskConfig
    from app.models.domain.behavior import BehaviorEvent
    from app.models.domain.track import TrackResult


class RuleBasedRiskEngine(IRiskEngine):
    """
    Rule-based risk scoring engine.

    Computes a weighted sum of risk factors and maps the result
    to a ``RiskLevel`` using configurable thresholds.
    """

    def __init__(self, config: RiskConfig) -> None:
        self._config = config
        logger.debug("RuleBasedRiskEngine created (model_type={}).", config.model_type)

    def evaluate(
        self,
        track: TrackResult,
        events: list[BehaviorEvent],
    ) -> RiskAssessment:
        """Evaluate risk for a single track."""
        # TODO: [Part 2] Compute individual risk factor scores
        # TODO: [Part 2] Apply weighted sum
        # TODO: [Part 2] Apply temporal decay
        # TODO: [Part 2] Generate human-readable explanation

        overall_score = 0.0
        risk_level = self.get_risk_level(overall_score)

        return RiskAssessment(
            track_id=track.track_id,
            risk_level=risk_level,
            overall_score=overall_score,
            events_considered=len(events),
            explanation="Risk assessment pending implementation.",
        )

    def evaluate_batch(
        self,
        tracks: list[TrackResult],
        events_map: dict[int, list[BehaviorEvent]],
    ) -> list[RiskAssessment]:
        """Evaluate risk for a batch of tracks."""
        assessments: list[RiskAssessment] = []
        for track in tracks:
            track_events = events_map.get(track.track_id, [])
            assessment = self.evaluate(track, track_events)
            assessments.append(assessment)
        return assessments

    def get_risk_level(self, score: float) -> RiskLevel:
        """Map a numeric score to a risk level."""
        thresholds = self._config.thresholds
        if score >= thresholds.high:
            return RiskLevel.HIGH
        if score >= thresholds.medium:
            return RiskLevel.MEDIUM
        if score >= thresholds.low:
            return RiskLevel.LOW
        return RiskLevel.NORMAL
