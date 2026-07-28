"""
Pose estimator implementation.

Wraps MediaPipe Pose (or YOLOv8-Pose) for human body keypoint estimation.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Sequence

import numpy as np
from loguru import logger

from app.core.interfaces import IPoseEstimator

if TYPE_CHECKING:
    from app.core.settings import PoseConfig
    from app.models.domain.pose import PoseResult


class MediaPipePoseEstimator(IPoseEstimator):
    """
    MediaPipe-based pose estimator.

    Estimates 33 body keypoints per person using the MediaPipe
    Pose solution.
    """

    def __init__(self, config: PoseConfig) -> None:
        self._config = config
        self._model = None
        logger.debug("MediaPipePoseEstimator created (model={}).", config.model)

    def load_model(self) -> None:
        """Load the MediaPipe Pose model."""
        # TODO: [Part 2] Initialize MediaPipe Pose
        # import mediapipe as mp
        # self._model = mp.solutions.pose.Pose(
        #     static_image_mode=False,
        #     model_complexity=1,
        #     smooth_landmarks=self._config.smooth_landmarks,
        #     min_detection_confidence=self._config.confidence,
        #     min_tracking_confidence=self._config.min_tracking_confidence,
        # )
        logger.info("MediaPipe Pose model loaded (stub).")

    def estimate(
        self,
        frame: np.ndarray,
        bboxes: Sequence[tuple[int, int, int, int]] | None = None,
    ) -> list[PoseResult]:
        """Estimate poses for detected persons."""
        # TODO: [Part 2] Crop person ROIs from bboxes
        # TODO: [Part 2] Run MediaPipe Pose on each crop
        # TODO: [Part 2] Convert landmarks to PoseResult
        # TODO: [Part 2] Map results back to original coordinates
        return []
