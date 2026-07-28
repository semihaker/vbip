"""
Frame domain model.

Represents a single video frame with metadata.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone

import numpy as np


@dataclass(slots=True)
class FrameData:
    """
    A single video frame with associated metadata.

    Attributes:
        image: BGR image as a NumPy array (H×W×3, uint8).
        frame_index: Zero-based frame counter.
        timestamp: UTC wall-clock time when the frame was captured.
        source_id: Identifier for the video source.
        width: Frame width in pixels.
        height: Frame height in pixels.
        fps: Source frame rate at capture time.
    """

    image: np.ndarray
    frame_index: int
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    source_id: str = "default"
    width: int = 0
    height: int = 0
    fps: float = 0.0

    def __post_init__(self) -> None:
        if self.image is not None and self.width == 0:
            self.height, self.width = self.image.shape[:2]
