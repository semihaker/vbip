"""
Risk scoring service.

Orchestrates risk evaluation using the pluggable risk engine.

IMPORTANT:
    Risk levels are behavioral observations (Normal / Low Risk /
    Medium Risk / High Risk).  They are NOT legal conclusions.
    Final decisions always belong to human operators.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from loguru import logger

from app.utils.decorators import handle_errors, log_execution

if TYPE_CHECKING:
    from app.core.interfaces import IRiskEngine
    from app.core.settings import RiskConfig
    from app.models.domain.behavior import BehaviorEvent
    from app.models.domain.risk import RiskAssessment
    from app.models.domain.track import TrackResult


class RiskService:
    """
    Application service for risk scoring.

    Wraps an ``IRiskEngine`` with event mapping, batch processing,
    and structured logging.
    """

    def __init__(self, engine: IRiskEngine, config: RiskConfig) -> None:
        self._engine = engine
        self._config = config
        self._assessment_count: int = 0

    @log_execution
    @handle_errors(default=None)
    def evaluate_track(
        self,
        track: TrackResult,
        events: list[BehaviorEvent],
    ) -> RiskAssessment | None:
        """Evaluate risk for a single track."""
        if not self._config.enabled:
            return None

        assessment = self._engine.evaluate(track, events)
        self._assessment_count += 1

        if assessment.is_elevated:
            logger.info(
                "Track {} risk: {} (score={:.2f})",
                track.track_id,
                assessment.risk_level,
                assessment.overall_score,
            )

        return assessment

    @log_execution
    @handle_errors(default=[])
    def evaluate_all(
        self,
        tracks: list[TrackResult],
        events_map: dict[int, list[BehaviorEvent]],
    ) -> list[RiskAssessment]:
        """Evaluate risk for all active tracks."""
        if not self._config.enabled:
            return []

        assessments = self._engine.evaluate_batch(tracks, events_map)
        self._assessment_count += len(assessments)
        return assessments

    @property
    def assessment_count(self) -> int:
        return self._assessment_count

    # TODO: [Part 2] Implement risk history tracking per person
    # TODO: [Part 2] Implement risk aggregation for store-wide metrics
