"""
Abstract Base Classes for the Vision Engine components.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import List

from vbip.pipelines.frame_processing import FrameContainer
from vbip.vision.schemas import DetectionResult, PersonPose, TrackResult


class BaseDetector(ABC):
    """Abstract interface for object detection models."""

    @abstractmethod
    def load_model(self) -> None:
        """Initialize and load model weights onto the target device."""
        pass

    @abstractmethod
    def detect(self, frame: FrameContainer) -> List[DetectionResult]:
        """Perform detection on a single frame."""
        pass

    @abstractmethod
    def detect_batch(self, frames: List[FrameContainer]) -> List[List[DetectionResult]]:
        """Perform detection on a batch of frames for higher throughput."""
        pass


class BaseTracker(ABC):
    """Abstract interface for multi-object trackers."""

    @abstractmethod
    def update(
        self, frame: FrameContainer, detections: List[DetectionResult]
    ) -> List[TrackResult]:
        """Update tracker state with new detections from the current frame."""
        pass

    @abstractmethod
    def reset(self) -> None:
        """Reset internal tracker state (e.g., when switching video sources)."""
        pass


class BasePoseEstimator(ABC):
    """Abstract interface for pose/keypoint estimation models."""

    @abstractmethod
    def load_model(self) -> None:
        """Initialize and load model weights."""
        pass

    @abstractmethod
    def estimate(
        self, frame: FrameContainer, tracks: List[TrackResult]
    ) -> List[PersonPose]:
        """Estimate poses for the provided tracks/bounding boxes."""
        pass
