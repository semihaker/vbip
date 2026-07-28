"""
Track domain model.

Represents a tracked individual across multiple frames.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone

import numpy as np


@dataclass(slots=True)
class TrackResult:
    """
    A single tracked object (person) across frames.

    Attributes:
        track_id: Unique identifier for this track.
        bbox: Current bounding box ``[x1, y1, x2, y2]``.
        confidence: Tracking confidence.
        age: Number of frames since the track was created.
        hits: Number of frames where the track was matched.
        time_since_update: Frames since last detection match.
        velocity: Estimated velocity ``[vx, vy]`` in pixels/frame.
        bbox_history: Recent bounding box history for trajectory analysis.
        first_seen: Timestamp when the track was first created.
        last_seen: Timestamp of the most recent update.
        is_confirmed: Whether the track is confirmed (enough hits).
    """

    track_id: int = 0
    bbox: np.ndarray = field(default_factory=lambda: np.zeros(4, dtype=np.float32))
    confidence: float = 0.0
    age: int = 0
    hits: int = 0
    time_since_update: int = 0
    velocity: np.ndarray = field(default_factory=lambda: np.zeros(2, dtype=np.float32))
    bbox_history: list[np.ndarray] = field(default_factory=list)
    first_seen: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    last_seen: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    is_confirmed: bool = False

    @property
    def center(self) -> tuple[float, float]:
        """Return the center ``(cx, cy)`` of the current bounding box."""
        x1, y1, x2, y2 = self.bbox
        return ((x1 + x2) / 2, (y1 + y2) / 2)

    @property
    def area(self) -> float:
        """Return the area of the current bounding box in pixels²."""
        x1, y1, x2, y2 = self.bbox
        return float(max(0, x2 - x1) * max(0, y2 - y1))

    @property
    def dwell_time_seconds(self) -> float:
        """Return how long this track has been alive in seconds."""
        return (self.last_seen - self.first_seen).total_seconds()
