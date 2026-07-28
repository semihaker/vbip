"""
Behavior analysis service.

Orchestrates observable behavior detection from pose, hand, and
tracking data.

IMPORTANT:
    This service ONLY identifies observable behavioral patterns.
    It NEVER makes legal conclusions or classifies anyone as a thief.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from loguru import logger

from app.utils.decorators import handle_errors, log_execution

if TYPE_CHECKING:
    from app.core.interfaces import IBehaviorAnalyzer
    from app.core.settings import BehaviorConfig
    from app.models.domain.behavior import BehaviorEvent
    from app.models.domain.hand import HandResult
    from app.models.domain.pose import PoseResult
    from app.models.domain.track import TrackResult


class BehaviorService:
    """
    Application service for behavior analysis.

    Wraps an ``IBehaviorAnalyzer`` with event aggregation, cooldown
    management, and structured logging.
    """

    def __init__(self, analyzer: IBehaviorAnalyzer, config: BehaviorConfig) -> None:
        self._analyzer = analyzer
        self._config = config
        self._total_events: int = 0

    @log_execution
    @handle_errors(default=[])
    def analyze(
        self,
        tracks: list[TrackResult],
        poses: list[PoseResult],
        hands: list[HandResult],
        frame_index: int,
    ) -> list[BehaviorEvent]:
        """
        Analyse current frame data and return behavioral events.

        Returns only events meeting the minimum confidence threshold.
        """
        if not self._config.enabled:
            return []

        events = self._analyzer.analyze(tracks, poses, hands, frame_index)

        # Filter by confidence threshold
        filtered = [e for e in events if e.confidence >= self._config.min_confidence]
        self._total_events += len(filtered)

        if filtered:
            logger.info(
                "Frame {}: {} behavioral events detected.",
                frame_index,
                len(filtered),
            )

        return filtered

    def reset(self) -> None:
        """Reset internal state."""
        self._analyzer.reset()
        logger.info("Behavior service reset.")

    @property
    def total_events(self) -> int:
        return self._total_events

    # TODO: [Part 2] Implement temporal event aggregation
    # TODO: [Part 2] Implement zone-based behavior analysis
    # TODO: [Part 2] Implement behavior pattern recognition
