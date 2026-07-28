"""
Strict data contracts using Pydantic v2.

These represent the core, domain-agnostic language of VBIP.
No plugin-specific data structures are allowed here.
"""

from __future__ import annotations

from typing import Any, Dict, List

from pydantic import BaseModel, ConfigDict, Field


class BoundingBox(BaseModel):
    """Standardized bounding box format."""
    model_config = ConfigDict(frozen=True)
    
    x1: float
    y1: float
    x2: float
    y2: float
    confidence: float = Field(ge=0.0, le=1.0)


class Point(BaseModel):
    """2D Point."""
    model_config = ConfigDict(frozen=True)
    
    x: float
    y: float


class FrameData(BaseModel):
    """Core domain representation of a video frame."""
    frame_id: int
    timestamp: float
    width: int
    height: int
    metadata: Dict[str, Any] = Field(default_factory=dict)


class TrackState(BaseModel):
    """State of an active track in the current frame."""
    track_id: str
    bbox: BoundingBox
    class_name: str
    is_active: bool = True
    metadata: Dict[str, Any] = Field(default_factory=dict)


class Zone(BaseModel):
    """A defined polygon zone in the video."""
    zone_id: str
    name: str
    polygon: List[Point]
    metadata: Dict[str, Any] = Field(default_factory=dict)


class CoreEvent(BaseModel):
    """An event triggered by a plugin."""
    event_id: str  # Must match an ID in the EventRegistry
    track_id: str | None = None
    zone_id: str | None = None
    frame_id: int
    timestamp: float
    confidence: float = Field(ge=0.0, le=1.0)


class CoreFeatureUpdate(BaseModel):
    """A feature value update to be pushed to the Feature Store."""
    entity_type: str  # e.g., 'track', 'zone'
    entity_id: str    # e.g., 'track_42', 'zone_A'
    feature_id: str   # Must match an ID in the FeatureRegistry
    value: Any
    timestamp: float
