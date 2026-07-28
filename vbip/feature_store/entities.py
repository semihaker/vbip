"""
Entities and enumerations for the Feature Store.
"""

from __future__ import annotations

from enum import StrEnum


class EntityType(StrEnum):
    """Types of entities that can have features associated with them."""
    TRACK = "track"        # A person or vehicle tracked over time
    ZONE = "zone"          # A spatial region in the video
    FRAME = "frame"        # The entire frame (global features)
    SESSION = "session"    # The entire video session


class FeatureValueType(StrEnum):
    """Underlying data types for features stored in memory."""
    FLOAT = "float"
    INTEGER = "integer"
    BOOLEAN = "boolean"
    STRING = "string"
    VECTOR = "vector"      # Numpy array or list of floats
    DICTIONARY = "dictionary"
