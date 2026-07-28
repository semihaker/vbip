"""
Custom exception hierarchy for the VBIP platform.

Every module raises its own domain-specific exception so that callers
can handle failures granularly.  All exceptions inherit from
``RetailAIError`` — catching it at the top level guarantees that the
application never crashes with an unhandled error.
"""

from __future__ import annotations


class RetailAIError(Exception):
    """Base exception for all VBIP platform errors."""

    def __init__(self, message: str = "An unexpected error occurred.", *args: object) -> None:
        self.message = message
        super().__init__(message, *args)


# ──────────────────────────────────────────────
# Configuration
# ──────────────────────────────────────────────

class ConfigurationError(RetailAIError):
    """Raised when configuration is invalid or missing."""


# ──────────────────────────────────────────────
# Video / Input
# ──────────────────────────────────────────────

class VideoError(RetailAIError):
    """Raised when a video source cannot be opened or read."""


class VideoConnectionError(VideoError):
    """Raised when a video stream connection fails."""


class VideoDecodeError(VideoError):
    """Raised when a frame cannot be decoded."""


# ──────────────────────────────────────────────
# Detection
# ──────────────────────────────────────────────

class DetectionError(RetailAIError):
    """Raised when object detection fails."""


class ModelLoadError(DetectionError):
    """Raised when a detection model cannot be loaded."""


# ──────────────────────────────────────────────
# Tracking
# ──────────────────────────────────────────────

class TrackingError(RetailAIError):
    """Raised when multi-object tracking fails."""


# ──────────────────────────────────────────────
# Pose Estimation
# ──────────────────────────────────────────────

class PoseError(RetailAIError):
    """Raised when pose estimation fails."""


# ──────────────────────────────────────────────
# Hand Detection
# ──────────────────────────────────────────────

class HandDetectionError(RetailAIError):
    """Raised when hand detection / tracking fails."""


# ──────────────────────────────────────────────
# Behavior Analysis
# ──────────────────────────────────────────────

class BehaviorError(RetailAIError):
    """Raised when behavior analysis fails."""


# ──────────────────────────────────────────────
# Risk Engine
# ──────────────────────────────────────────────

class RiskError(RetailAIError):
    """Raised when risk scoring fails."""


# ──────────────────────────────────────────────
# Database
# ──────────────────────────────────────────────

class DatabaseError(RetailAIError):
    """Raised when a database operation fails."""


class DatabaseConnectionError(DatabaseError):
    """Raised when the database connection cannot be established."""


# ──────────────────────────────────────────────
# GPU / Hardware
# ──────────────────────────────────────────────

class GPUError(RetailAIError):
    """Raised when GPU initialization or operations fail."""


class GPUOutOfMemoryError(GPUError):
    """Raised when GPU memory is exhausted."""


# ──────────────────────────────────────────────
# Pipeline
# ──────────────────────────────────────────────

class PipelineError(RetailAIError):
    """Raised when the video analysis pipeline encounters an error."""


# ──────────────────────────────────────────────
# API
# ──────────────────────────────────────────────

class APIError(RetailAIError):
    """Raised when an API request fails validation or processing."""


class AuthenticationError(APIError):
    """Raised when API authentication fails."""
