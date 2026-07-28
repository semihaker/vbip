"""
Behavior domain model.

Represents observable behavioral events detected by the analysis engine.

IMPORTANT:
    These events describe *what the system observed*, NOT intent or guilt.
    The system NEVER makes legal conclusions.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone

from app.core.constants import BehaviorEventType


@dataclass(slots=True)
class BehaviorEvent:
    """
    A single observable behavioral event.

    Attributes:
        event_type: Category of the observed behavior.
        track_id: The tracked person associated with this event.
        confidence: How confident the system is in this observation.
        frame_index: Frame number when the event was detected.
        timestamp: UTC wall-clock time of the event.
        duration_frames: How many frames the behavior has been ongoing.
        metadata: Additional context (e.g., zone ID, angle).
        description: Human-readable description of the observation.
    """

    event_type: BehaviorEventType
    track_id: int
    confidence: float
    frame_index: int = 0
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    duration_frames: int = 1
    metadata: dict[str, object] = field(default_factory=dict)
    description: str = ""
