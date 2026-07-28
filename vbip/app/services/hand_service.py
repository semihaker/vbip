"""
Hand detection service.

Orchestrates hand detection and landmark tracking.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np
from loguru import logger

from app.utils.decorators import handle_errors, log_execution

if TYPE_CHECKING:
    from app.core.interfaces import IHandDetector
    from app.core.settings import HandsConfig
    from app.models.domain.hand import HandResult


class HandService:
    """
    Application service for hand detection and tracking.

    Wraps an ``IHandDetector`` with configuration checks and
    error handling.
    """

    def __init__(self, detector: IHandDetector, config: HandsConfig) -> None:
        self._detector = detector
        self._config = config
        self._is_ready: bool = False

    def initialize(self) -> None:
        """Load the hand detection model."""
        if not self._config.enabled:
            logger.info("Hand detection disabled in config.")
            return
        logger.info("Initializing hand service (model={})...", self._config.model)
        self._detector.load_model()
        self._is_ready = True
        logger.info("Hand service ready.")

    @log_execution
    @handle_errors(default=[])
    def detect(
        self,
        frame: np.ndarray,
        bboxes: list[tuple[int, int, int, int]] | None = None,
    ) -> list[HandResult]:
        """Detect hands and return landmarks."""
        if not self._is_ready:
            return []
        return self._detector.detect(frame, bboxes)

    @property
    def is_enabled(self) -> bool:
        return self._config.enabled

    @property
    def is_ready(self) -> bool:
        return self._is_ready

    # TODO: [Part 2] Implement hand gesture classification
    # TODO: [Part 2] Implement hand-object interaction detection
