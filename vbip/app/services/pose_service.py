"""
Pose estimation service.

Orchestrates human pose estimation for tracked individuals.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np
from loguru import logger

from app.utils.decorators import handle_errors, log_execution

if TYPE_CHECKING:
    from app.core.interfaces import IPoseEstimator
    from app.core.settings import PoseConfig
    from app.models.domain.pose import PoseResult


class PoseService:
    """
    Application service for pose estimation.

    Wraps an ``IPoseEstimator`` with configuration checks and
    error handling.
    """

    def __init__(self, estimator: IPoseEstimator, config: PoseConfig) -> None:
        self._estimator = estimator
        self._config = config
        self._is_ready: bool = False

    def initialize(self) -> None:
        """Load the pose estimation model."""
        if not self._config.enabled:
            logger.info("Pose estimation disabled in config.")
            return
        logger.info("Initializing pose service (model={})...", self._config.model)
        self._estimator.load_model()
        self._is_ready = True
        logger.info("Pose service ready.")

    @log_execution
    @handle_errors(default=[])
    def estimate(
        self,
        frame: np.ndarray,
        bboxes: list[tuple[int, int, int, int]] | None = None,
    ) -> list[PoseResult]:
        """Estimate poses for detected persons."""
        if not self._is_ready:
            return []
        return self._estimator.estimate(frame, bboxes)

    @property
    def is_enabled(self) -> bool:
        return self._config.enabled

    @property
    def is_ready(self) -> bool:
        return self._is_ready

    # TODO: [Part 2] Implement pose smoothing over time
    # TODO: [Part 2] Implement pose-based action recognition
