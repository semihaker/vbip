"""
Hand domain model.

Represents hand detection and landmark tracking results.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

import numpy as np


class Handedness(StrEnum):
    """Which hand was detected."""

    LEFT = "left"
    RIGHT = "right"
    UNKNOWN = "unknown"


# MediaPipe Hand landmark indices
HAND_LANDMARKS = {
    "wrist": 0,
    "thumb_cmc": 1,
    "thumb_mcp": 2,
    "thumb_ip": 3,
    "thumb_tip": 4,
    "index_mcp": 5,
    "index_pip": 6,
    "index_dip": 7,
    "index_tip": 8,
    "middle_mcp": 9,
    "middle_pip": 10,
    "middle_dip": 11,
    "middle_tip": 12,
    "ring_mcp": 13,
    "ring_pip": 14,
    "ring_dip": 15,
    "ring_tip": 16,
    "pinky_mcp": 17,
    "pinky_pip": 18,
    "pinky_dip": 19,
    "pinky_tip": 20,
}


@dataclass(slots=True)
class HandResult:
    """
    Hand detection result for a single hand.

    Attributes:
        track_id: Associated person track ID (``-1`` if unassociated).
        landmarks: Hand landmarks as a (21, 3) array ``[x, y, z]``.
        handedness: Left or right hand classification.
        confidence: Detection confidence.
        bbox: Bounding box of the hand region.
        is_open: Whether the hand appears open (fingers extended).
        is_grasping: Whether the hand appears to be grasping.
    """

    track_id: int = -1
    landmarks: np.ndarray = field(
        default_factory=lambda: np.zeros((21, 3), dtype=np.float32)
    )
    handedness: Handedness = Handedness.UNKNOWN
    confidence: float = 0.0
    bbox: np.ndarray = field(
        default_factory=lambda: np.zeros(4, dtype=np.float32)
    )
    is_open: bool = False
    is_grasping: bool = False

    def get_landmark(self, name: str) -> np.ndarray:
        """Return ``[x, y, z]`` for the named landmark."""
        idx = HAND_LANDMARKS[name]
        return self.landmarks[idx]

    @property
    def fingertips(self) -> np.ndarray:
        """Return a (5, 3) array of fingertip positions."""
        tip_indices = [4, 8, 12, 16, 20]
        return self.landmarks[tip_indices]
