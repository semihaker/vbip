"""
Pose domain model.

Represents human pose estimation results (body keypoints).
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np


# MediaPipe Pose landmark indices
POSE_LANDMARKS = {
    "nose": 0,
    "left_eye_inner": 1,
    "left_eye": 2,
    "left_eye_outer": 3,
    "right_eye_inner": 4,
    "right_eye": 5,
    "right_eye_outer": 6,
    "left_ear": 7,
    "right_ear": 8,
    "mouth_left": 9,
    "mouth_right": 10,
    "left_shoulder": 11,
    "right_shoulder": 12,
    "left_elbow": 13,
    "right_elbow": 14,
    "left_wrist": 15,
    "right_wrist": 16,
    "left_pinky": 17,
    "right_pinky": 18,
    "left_index": 19,
    "right_index": 20,
    "left_thumb": 21,
    "right_thumb": 22,
    "left_hip": 23,
    "right_hip": 24,
    "left_knee": 25,
    "right_knee": 26,
    "left_ankle": 27,
    "right_ankle": 28,
    "left_heel": 29,
    "right_heel": 30,
    "left_foot_index": 31,
    "right_foot_index": 32,
}


@dataclass(slots=True)
class PoseResult:
    """
    Pose estimation result for a single person.

    Attributes:
        track_id: Associated track ID (``-1`` if unassociated).
        keypoints: Body keypoints as an (N, 3) array ``[x, y, confidence]``.
        visibility: Per-keypoint visibility scores.
        bbox: Bounding box used for pose cropping.
        confidence: Overall pose detection confidence.
    """

    track_id: int = -1
    keypoints: np.ndarray = field(
        default_factory=lambda: np.zeros((33, 3), dtype=np.float32)
    )
    visibility: np.ndarray = field(
        default_factory=lambda: np.zeros(33, dtype=np.float32)
    )
    bbox: np.ndarray = field(
        default_factory=lambda: np.zeros(4, dtype=np.float32)
    )
    confidence: float = 0.0

    def get_landmark(self, name: str) -> np.ndarray:
        """
        Return ``[x, y, confidence]`` for the named landmark.

        Raises ``KeyError`` if the landmark name is invalid.
        """
        idx = POSE_LANDMARKS[name]
        return self.keypoints[idx]

    @property
    def is_valid(self) -> bool:
        """Return ``True`` if enough keypoints are visible."""
        return float(self.visibility.mean()) > 0.3
