"""
Abstract base classes (interfaces) for every domain module.

Each interface follows the **Interface Segregation Principle** — callers
depend only on the methods they actually use.  Implementations are
injected via the DI container so that every module can be swapped or
mocked independently.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Any, Generic, Sequence, TypeVar

import numpy as np

if TYPE_CHECKING:
    from app.core.constants import RiskLevel
    from app.models.domain.behavior import BehaviorEvent
    from app.models.domain.detection import DetectionResult
    from app.models.domain.frame import FrameData
    from app.models.domain.hand import HandResult
    from app.models.domain.pose import PoseResult
    from app.models.domain.risk import RiskAssessment
    from app.models.domain.track import TrackResult

# Generic type for repository entities
T = TypeVar("T")


# ──────────────────────────────────────────────
# Module 1 — Video Input
# ──────────────────────────────────────────────

class IVideoSource(ABC):
    """
    Interface for video input sources.

    Implementations may wrap a local file, webcam, or RTSP stream.
    """

    @abstractmethod
    def open(self) -> None:
        """Open the video source."""

    @abstractmethod
    def read(self) -> FrameData | None:
        """Read the next frame.  Returns ``None`` on EOF or failure."""

    @abstractmethod
    def is_opened(self) -> bool:
        """Return ``True`` if the source is currently open."""

    @abstractmethod
    def release(self) -> None:
        """Release all resources held by the video source."""

    @abstractmethod
    def get_fps(self) -> float:
        """Return the source frame rate."""

    @abstractmethod
    def get_frame_size(self) -> tuple[int, int]:
        """Return (width, height) of the source."""


# ──────────────────────────────────────────────
# Module 2 — Frame Processing
# ──────────────────────────────────────────────

class IFrameProcessor(ABC):
    """
    Interface for frame pre-processing.

    Handles resizing, color-space conversion, normalisation, and any
    augmentations required before inference.
    """

    @abstractmethod
    def preprocess(self, frame: np.ndarray) -> np.ndarray:
        """Apply pre-processing to a raw BGR frame."""

    @abstractmethod
    def postprocess(self, frame: np.ndarray) -> np.ndarray:
        """Apply post-processing (e.g., annotation overlay)."""


# ──────────────────────────────────────────────
# Module 3 — Person Detection
# ──────────────────────────────────────────────

class IDetector(ABC):
    """
    Interface for object / person detection.

    Implementations wrap YOLO, Faster-RCNN, or ONNX models.
    """

    @abstractmethod
    def load_model(self) -> None:
        """Load the detection model into memory."""

    @abstractmethod
    def detect(self, frame: np.ndarray) -> DetectionResult:
        """Run detection on a single frame."""

    @abstractmethod
    def warmup(self, img_size: tuple[int, int] = (640, 640)) -> None:
        """Warm up the model with a dummy input."""


# ──────────────────────────────────────────────
# Module 4 — Multi-Object Tracking
# ──────────────────────────────────────────────

class ITracker(ABC):
    """
    Interface for multi-object tracking.

    Implementations wrap DeepSORT, ByteTrack, or similar algorithms.
    """

    @abstractmethod
    def update(
        self,
        detections: DetectionResult,
        frame: np.ndarray,
    ) -> list[TrackResult]:
        """Update tracks with new detections and return active tracks."""

    @abstractmethod
    def reset(self) -> None:
        """Reset all tracked objects."""

    @abstractmethod
    def get_active_tracks(self) -> list[TrackResult]:
        """Return currently active (confirmed) tracks."""


# ──────────────────────────────────────────────
# Module 5 — Pose Estimation
# ──────────────────────────────────────────────

class IPoseEstimator(ABC):
    """
    Interface for human pose estimation.

    Implementations wrap MediaPipe Pose or YOLOv8-Pose.
    """

    @abstractmethod
    def estimate(
        self,
        frame: np.ndarray,
        bboxes: Sequence[tuple[int, int, int, int]] | None = None,
    ) -> list[PoseResult]:
        """Estimate poses for detected persons."""

    @abstractmethod
    def load_model(self) -> None:
        """Load the pose estimation model."""


# ──────────────────────────────────────────────
# Module 6 — Hand Tracking
# ──────────────────────────────────────────────

class IHandDetector(ABC):
    """
    Interface for hand detection and landmark tracking.
    """

    @abstractmethod
    def detect(
        self,
        frame: np.ndarray,
        bboxes: Sequence[tuple[int, int, int, int]] | None = None,
    ) -> list[HandResult]:
        """Detect hands and return landmarks."""

    @abstractmethod
    def load_model(self) -> None:
        """Load the hand detection model."""


# ──────────────────────────────────────────────
# Module 7 — Behavior Analysis
# ──────────────────────────────────────────────

class IBehaviorAnalyzer(ABC):
    """
    Interface for behavioral event detection.

    Implementations analyse pose, hand, and track data to identify
    *observable* behavioral events.  The analyser NEVER makes legal
    conclusions — only factual observations.
    """

    @abstractmethod
    def analyze(
        self,
        tracks: list[TrackResult],
        poses: list[PoseResult],
        hands: list[HandResult],
        frame_index: int,
    ) -> list[BehaviorEvent]:
        """Analyse current state and return detected behavioral events."""

    @abstractmethod
    def reset(self) -> None:
        """Reset internal state (e.g., temporal buffers)."""


# ──────────────────────────────────────────────
# Module 8 — Risk Engine
# ──────────────────────────────────────────────

class IRiskEngine(ABC):
    """
    Interface for the risk scoring engine.

    Implementations compute a per-track risk score from accumulated
    behavioral events and produce a ``RiskLevel``.
    """

    @abstractmethod
    def evaluate(
        self,
        track: TrackResult,
        events: list[BehaviorEvent],
    ) -> RiskAssessment:
        """Evaluate risk for a single track."""

    @abstractmethod
    def evaluate_batch(
        self,
        tracks: list[TrackResult],
        events_map: dict[int, list[BehaviorEvent]],
    ) -> list[RiskAssessment]:
        """Evaluate risk for a batch of tracks."""

    @abstractmethod
    def get_risk_level(self, score: float) -> RiskLevel:
        """Map a numeric score to a ``RiskLevel`` enum value."""


# ──────────────────────────────────────────────
# Repository Pattern (Generic)
# ──────────────────────────────────────────────

class IRepository(ABC, Generic[T]):
    """
    Generic repository interface following the Repository Pattern.

    Provides CRUD operations decoupled from persistence technology.
    """

    @abstractmethod
    async def add(self, entity: T) -> T:
        """Persist a new entity."""

    @abstractmethod
    async def get_by_id(self, entity_id: int) -> T | None:
        """Retrieve an entity by its primary key."""

    @abstractmethod
    async def get_all(self, limit: int = 100, offset: int = 0) -> list[T]:
        """Retrieve a paginated list of entities."""

    @abstractmethod
    async def update(self, entity: T) -> T:
        """Update an existing entity."""

    @abstractmethod
    async def delete(self, entity_id: int) -> bool:
        """Delete an entity by its primary key.  Returns success."""

    @abstractmethod
    async def count(self) -> int:
        """Return the total number of entities."""


# ──────────────────────────────────────────────
# Event Bus
# ──────────────────────────────────────────────

class IEventBus(ABC):
    """
    Internal publish/subscribe event bus.

    Decouples modules — e.g., the risk engine can react to behavior
    events without a direct dependency on the behavior analyser.
    """

    @abstractmethod
    def subscribe(self, event_type: str, handler: Any) -> None:
        """Subscribe a handler to an event type."""

    @abstractmethod
    def publish(self, event_type: str, data: Any) -> None:
        """Publish an event to all subscribed handlers."""

    @abstractmethod
    def unsubscribe(self, event_type: str, handler: Any) -> None:
        """Unsubscribe a handler from an event type."""


# ──────────────────────────────────────────────
# Pipeline Orchestrator
# ──────────────────────────────────────────────

class IPipeline(ABC):
    """
    Interface for the main video analysis pipeline orchestrator.
    """

    @abstractmethod
    def start(self) -> None:
        """Start the pipeline."""

    @abstractmethod
    def stop(self) -> None:
        """Stop the pipeline gracefully."""

    @abstractmethod
    def pause(self) -> None:
        """Pause the pipeline."""

    @abstractmethod
    def resume(self) -> None:
        """Resume a paused pipeline."""

    @abstractmethod
    def get_status(self) -> str:
        """Return the current pipeline status."""
