"""
Multi-object tracker implementation.

Wraps DeepSORT (or ByteTrack) for person tracking across frames.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np
from loguru import logger

from app.core.interfaces import ITracker

if TYPE_CHECKING:
    from app.core.settings import TrackingConfig
    from app.models.domain.detection import DetectionResult
    from app.models.domain.track import TrackResult


class DeepSORTTracker(ITracker):
    """
    DeepSORT-based multi-object tracker.

    Wraps ``deep_sort_realtime`` for real-time person tracking
    with appearance embeddings.
    """

    def __init__(self, config: TrackingConfig) -> None:
        self._config = config
        self._tracker = None
        self._active_tracks: list[TrackResult] = []
        logger.debug("DeepSORTTracker created (algorithm={}).", config.algorithm)

    def _initialize_tracker(self) -> None:
        """Lazily initialize the DeepSORT tracker."""
        # TODO: [Part 2] Initialize deep_sort_realtime.DeepSort
        # from deep_sort_realtime.deepsort_tracker import DeepSort
        # self._tracker = DeepSort(
        #     max_age=self._config.max_age,
        #     n_init=self._config.min_hits,
        #     max_iou_distance=1 - self._config.iou_threshold,
        #     max_cosine_distance=self._config.max_cosine_distance,
        #     nn_budget=self._config.nn_budget,
        #     embedder=self._config.embedder,
        # )
        logger.info("DeepSORT tracker initialized (stub).")

    def update(
        self,
        detections: DetectionResult,
        frame: np.ndarray,
    ) -> list[TrackResult]:
        """Update tracks with new detections."""
        if self._tracker is None:
            self._initialize_tracker()

        # TODO: [Part 2] Convert DetectionResult to DeepSORT format
        # TODO: [Part 2] Run tracker.update_tracks()
        # TODO: [Part 2] Convert DeepSORT tracks to TrackResult

        self._active_tracks = []  # Placeholder
        return self._active_tracks

    def reset(self) -> None:
        """Reset all tracks."""
        self._tracker = None
        self._active_tracks.clear()
        logger.info("Tracker reset.")

    def get_active_tracks(self) -> list[TrackResult]:
        """Return currently active tracks."""
        return self._active_tracks
