"""
Hand detector implementation.

Wraps MediaPipe Hands for hand landmark detection and tracking.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Sequence

import numpy as np
from loguru import logger

from app.core.interfaces import IHandDetector

if TYPE_CHECKING:
    from app.core.settings import HandsConfig
    from app.models.domain.hand import HandResult


class MediaPipeHandDetector(IHandDetector):
    """
    MediaPipe-based hand detector.

    Detects up to ``max_hands`` hands and returns 21 landmarks each.
    """

    def __init__(self, config: HandsConfig) -> None:
        self._config = config
        self._model = None
        logger.debug("MediaPipeHandDetector created (model={}).", config.model)

    def load_model(self) -> None:
        """Load the MediaPipe Hands model."""
        # TODO: [Part 2] Initialize MediaPipe Hands
        # import mediapipe as mp
        # self._model = mp.solutions.hands.Hands(
        #     static_image_mode=False,
        #     max_num_hands=self._config.max_hands,
        #     min_detection_confidence=self._config.confidence,
        #     min_tracking_confidence=self._config.min_tracking_confidence,
        # )
        logger.info("MediaPipe Hands model loaded (stub).")

    def detect(
        self,
        frame: np.ndarray,
        bboxes: Sequence[tuple[int, int, int, int]] | None = None,
    ) -> list[HandResult]:
        """Detect hands and return landmarks."""
        # TODO: [Part 2] Run MediaPipe Hands on frame or person crops
        # TODO: [Part 2] Convert landmarks to HandResult
        # TODO: [Part 2] Classify handedness and gestures
        return []
