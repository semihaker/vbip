"""
Metadata definitions for platform registries using Pydantic v2.
"""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field


class EventCategory(StrEnum):
    """Broad categories for observable events."""
    MOVEMENT = "movement"
    SAFETY = "safety"
    SECURITY = "security"
    ANOMALY = "anomaly"
    INTERACTION = "interaction"


class EventPriority(StrEnum):
    """Priority levels for event handling."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class FeatureCategory(StrEnum):
    """Categories of features tracked in the feature store."""
    VISUAL = "visual"
    BEHAVIORAL = "behavioral"
    TEMPORAL = "temporal"
    SPATIAL = "spatial"


class EventDefinition(BaseModel):
    """
    Definition of a registered domain event.
    
    Data contract enforcing strict types. No untyped dicts.
    """
    model_config = ConfigDict(frozen=True)

    event_id: str = Field(..., description="Unique string identifier (e.g., 'retail.loitering')")
    name: str = Field(..., description="Human readable name")
    description: str = Field(default="", description="Detailed explanation of what this event represents")
    category: EventCategory
    priority: EventPriority = EventPriority.LOW
    base_risk_weight: float = Field(default=0.0, ge=0.0, le=1.0, description="Base weight contribution to risk score")
    plugin_source: str = Field(..., description="Name of the plugin that registered this event")


class FeatureDefinition(BaseModel):
    """
    Definition of a registered feature (e.g., specific pose anomaly, velocity vector).
    """
    model_config = ConfigDict(frozen=True)

    feature_id: str = Field(..., description="Unique string identifier (e.g., 'pose.shoulder_angle')")
    name: str = Field(..., description="Human readable name")
    description: str = Field(default="")
    category: FeatureCategory
    dtype: str = Field(..., description="Expected data type string (e.g., 'float32', 'vector[3]')")
    plugin_source: str = Field(..., description="Name of the plugin that registered this feature")
