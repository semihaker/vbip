"""
Vision-specific data contracts extending the core feature store schemas.
"""

from __future__ import annotations

from typing import List

from pydantic import BaseModel, ConfigDict

from vbip.feature_store.schemas import BoundingBox, Point


class DetectionResult(BaseModel):
    """Result of an object detection model on a single object."""
    model_config = ConfigDict(frozen=True)

    bbox: BoundingBox
    class_id: int
    class_name: str


class TrackResult(BaseModel):
    """Result of a multi-object tracker on a single object."""
    model_config = ConfigDict(frozen=True)

    track_id: str
    bbox: BoundingBox
    class_id: int
    class_name: str
    is_active: bool = True
    # Can contain velocity vectors, age, etc. in a real system


class PoseKeypoint(BaseModel):
    """A single keypoint from a pose estimation model."""
    model_config = ConfigDict(frozen=True)

    point: Point
    confidence: float
    name: str  # e.g., 'left_shoulder', 'right_ankle'


class PersonPose(BaseModel):
    """Complete skeletal pose for a single person."""
    model_config = ConfigDict(frozen=True)

    track_id: str | None = None  # Optional mapping to a tracked entity
    keypoints: List[PoseKeypoint]
    overall_confidence: float
