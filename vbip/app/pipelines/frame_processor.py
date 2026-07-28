"""
Frame processor.

Handles pre-processing and post-processing of video frames:
resizing, colour-space conversion, normalisation, and annotation overlay.
"""

from __future__ import annotations

import cv2
import numpy as np
from loguru import logger

from app.core.interfaces import IFrameProcessor
from app.core.settings import VideoConfig


class FrameProcessor(IFrameProcessor):
    """
    Default frame pre/post-processor.

    Pre-processing:
        - Resize to inference dimensions
        - BGR → RGB conversion (if needed by model)

    Post-processing:
        - Annotation overlay (bounding boxes, labels)
    """

    def __init__(self, config: VideoConfig) -> None:
        self._config = config
        logger.debug("FrameProcessor initialised ({}x{}).", config.width, config.height)

    def preprocess(self, frame: np.ndarray) -> np.ndarray:
        """Apply pre-processing to a raw BGR frame."""
        if frame is None:
            return frame

        h, w = frame.shape[:2]
        target_w, target_h = self._config.width, self._config.height

        # Resize if needed
        if w != target_w or h != target_h:
            frame = cv2.resize(frame, (target_w, target_h), interpolation=cv2.INTER_LINEAR)

        return frame

    def postprocess(self, frame: np.ndarray) -> np.ndarray:
        """Apply post-processing (placeholder for annotation overlay)."""
        # TODO: [Part 2] Draw bounding boxes, track IDs, risk labels
        # TODO: [Part 2] Draw pose skeletons
        # TODO: [Part 2] Draw hand landmarks
        # TODO: [Part 2] Draw risk indicators
        return frame
