"""
Detection service.

Orchestrates person detection using a pluggable detector backend.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np
from loguru import logger

from app.utils.decorators import handle_errors, log_execution

if TYPE_CHECKING:
    from app.core.interfaces import IDetector
    from app.core.settings import DetectionConfig
    from app.models.domain.detection import DetectionResult


class DetectionService:
    """
    Application service for person detection.

    Wraps an ``IDetector`` with warmup, error handling, and
    performance logging.
    """

    def __init__(self, detector: IDetector, config: DetectionConfig) -> None:
        self._detector = detector
        self._config = config
        self._is_ready: bool = False
        self._total_detections: int = 0

    def initialize(self) -> None:
        """Load model and warm up."""
        logger.info("Initializing detection service (model={})...", self._config.model)
        self._detector.load_model()
        self._detector.warmup((self._config.img_size, self._config.img_size))
        self._is_ready = True
        logger.info("Detection service ready.")

    @log_execution
    @handle_errors(default=None)
    def detect(self, frame: np.ndarray) -> DetectionResult | None:
        """Run detection on a single frame."""
        if not self._is_ready:
            logger.warning("Detection service not initialized.")
            return None

        result = self._detector.detect(frame)
        self._total_detections += result.count
        return result

    @property
    def is_ready(self) -> bool:
        return self._is_ready

    @property
    def total_detections(self) -> int:
        return self._total_detections

    # TODO: [Part 2] Implement batch detection
    # TODO: [Part 2] Implement detection filtering by ROI zones
