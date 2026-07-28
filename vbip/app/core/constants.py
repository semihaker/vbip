"""
Application-wide constants and enumerations.

All enumerations are immutable and used across every layer of the
application.  Risk levels intentionally use neutral language — the
system NEVER makes legal conclusions.
"""

from __future__ import annotations

from enum import StrEnum, auto


# ──────────────────────────────────────────────
# Risk Classification
# ──────────────────────────────────────────────

class RiskLevel(StrEnum):
    """
    Behavioral risk level assigned to a tracked individual.

    IMPORTANT:
        These labels describe *observable behavioral risk*, NOT guilt.
        Final decisions always belong to human operators.
    """

    NORMAL = "Normal"
    LOW = "Low Risk"
    MEDIUM = "Medium Risk"
    HIGH = "High Risk"


# ──────────────────────────────────────────────
# Compute Device
# ──────────────────────────────────────────────

class DeviceType(StrEnum):
    """Compute device for inference."""

    CPU = "cpu"
    CUDA = "cuda"


# ──────────────────────────────────────────────
# Pipeline Status
# ──────────────────────────────────────────────

class PipelineStatus(StrEnum):
    """Lifecycle state of the video analysis pipeline."""

    IDLE = auto()
    RUNNING = auto()
    PAUSED = auto()
    STOPPED = auto()
    ERROR = auto()


# ──────────────────────────────────────────────
# Behavior Event Types
# ──────────────────────────────────────────────

class BehaviorEventType(StrEnum):
    """
    Observable behavior categories.

    These describe *what the system observed*, not intent.
    """

    LOITERING = "loitering"
    RAPID_MOVEMENT = "rapid_movement"
    CONCEALMENT_GESTURE = "concealment_gesture"
    UNUSUAL_POSTURE = "unusual_posture"
    ZONE_VIOLATION = "zone_violation"
    EXTENDED_REACH = "extended_reach"
    LOOKING_AROUND = "looking_around"
    CROWDING = "crowding"
    HAND_IN_BAG = "hand_in_bag"
    ITEM_INTERACTION = "item_interaction"


# ──────────────────────────────────────────────
# Tracking
# ──────────────────────────────────────────────

class TrackingAlgorithm(StrEnum):
    """Supported multi-object tracking algorithms."""

    DEEPSORT = "deepsort"
    BYTETRACK = "bytetrack"


# ──────────────────────────────────────────────
# Pose / Hand Model Backends
# ──────────────────────────────────────────────

class PoseBackend(StrEnum):
    """Supported pose estimation backends."""

    MEDIAPIPE = "mediapipe"
    YOLOV8_POSE = "yolov8-pose"


class HandBackend(StrEnum):
    """Supported hand detection backends."""

    MEDIAPIPE = "mediapipe"


# ──────────────────────────────────────────────
# Environment
# ──────────────────────────────────────────────

class Environment(StrEnum):
    """Application runtime environment."""

    DEVELOPMENT = "development"
    STAGING = "staging"
    PRODUCTION = "production"
