"""
Detection domain model.

Represents the output of the person detection module.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np


@dataclass(slots=True)
class Detection:
    """
    A single object detection.

    Attributes:
        bbox: Bounding box as ``[x1, y1, x2, y2]`` in pixel coordinates.
        confidence: Detection confidence in ``[0, 1]``.
        class_id: COCO class ID (0 = person).
        class_name: Human-readable class name.
    """

    bbox: np.ndarray  # shape (4,)
    confidence: float
    class_id: int = 0
    class_name: str = "person"


@dataclass(slots=True)
class DetectionResult:
    """
    Aggregated detection output for a single frame.

    Attributes:
        detections: List of individual detections.
        frame_index: Frame on which detections were made.
        inference_time_ms: Model inference time in milliseconds.
    """

    detections: list[Detection] = field(default_factory=list)
    frame_index: int = 0
    inference_time_ms: float = 0.0

    @property
    def count(self) -> int:
        """Number of detections."""
        return len(self.detections)

    @property
    def bboxes(self) -> np.ndarray:
        """All bounding boxes as an (N, 4) array."""
        if not self.detections:
            return np.empty((0, 4), dtype=np.float32)
        return np.array([d.bbox for d in self.detections], dtype=np.float32)

    @property
    def confidences(self) -> np.ndarray:
        """All confidences as an (N,) array."""
        return np.array([d.confidence for d in self.detections], dtype=np.float32)
