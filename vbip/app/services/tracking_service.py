"""
Tracking service.

Orchestrates multi-object tracking (MOT) across frames.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np
from loguru import logger

from app.utils.decorators import handle_errors, log_execution

if TYPE_CHECKING:
    from app.core.interfaces import ITracker
    from app.core.settings import TrackingConfig
    from app.models.domain.detection import DetectionResult
    from app.models.domain.track import TrackResult


class TrackingService:
    """
    Application service for multi-object tracking.

    Wraps an ``ITracker`` with track management, statistics,
    and error handling.
    """

    def __init__(self, tracker: ITracker, config: TrackingConfig) -> None:
        self._tracker = tracker
        self._config = config
        self._total_tracks_created: int = 0
        self._active_track_count: int = 0

    @log_execution
    @handle_errors(default=[])
    def update(
        self,
        detections: DetectionResult,
        frame: np.ndarray,
    ) -> list[TrackResult]:
        """Update tracks with new detections."""
        tracks = self._tracker.update(detections, frame)
        self._active_track_count = len(tracks)
        return tracks

    def reset(self) -> None:
        """Reset all tracks."""
        self._tracker.reset()
        self._active_track_count = 0
        logger.info("Tracking service reset.")

    def get_active_tracks(self) -> list[TrackResult]:
        """Return currently active tracks."""
        return self._tracker.get_active_tracks()

    @property
    def active_track_count(self) -> int:
        return self._active_track_count

    # TODO: [Part 2] Implement track history management
    # TODO: [Part 2] Implement re-identification across camera views
