"""
Video file and stream utility functions.

Provides helpers for video validation, metadata extraction, and
format handling.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import cv2
from loguru import logger

from app.core.exceptions import VideoError

# Supported video file extensions
SUPPORTED_VIDEO_EXTENSIONS: frozenset[str] = frozenset({
    ".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv",
    ".webm", ".m4v", ".mpg", ".mpeg", ".ts",
})


@dataclass(frozen=True)
class VideoMetadata:
    """Metadata extracted from a video source."""

    width: int
    height: int
    fps: float
    total_frames: int
    duration_seconds: float
    codec: str
    source: str


def validate_video_source(source: str | int) -> bool:
    """
    Validate that a video source is accessible.

    Args:
        source: File path, RTSP URL, or device index.

    Returns:
        ``True`` if the source can be opened.
    """
    if isinstance(source, int):
        # Webcam device
        cap = cv2.VideoCapture(source)
        opened = cap.isOpened()
        cap.release()
        return opened

    source_str = str(source)

    # RTSP / HTTP stream
    if source_str.startswith(("rtsp://", "http://", "https://")):
        logger.info("Stream URL detected: {}", source_str)
        return True  # Cannot fully validate without connecting

    # File path
    path = Path(source_str)
    if not path.exists():
        logger.error("Video file not found: {}", path)
        return False

    if path.suffix.lower() not in SUPPORTED_VIDEO_EXTENSIONS:
        logger.error("Unsupported video format: {}", path.suffix)
        return False

    return True


def get_video_metadata(source: str | int) -> VideoMetadata:
    """
    Extract metadata from a video source.

    Args:
        source: File path, RTSP URL, or device index.

    Returns:
        ``VideoMetadata`` with dimensions, FPS, duration, etc.

    Raises:
        VideoError: If the source cannot be opened.
    """
    cap = cv2.VideoCapture(source if isinstance(source, int) else str(source))

    if not cap.isOpened():
        raise VideoError(f"Cannot open video source: {source}")

    try:
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        fourcc = int(cap.get(cv2.CAP_PROP_FOURCC))
        codec = "".join([chr((fourcc >> 8 * i) & 0xFF) for i in range(4)])
        duration = total_frames / fps if fps > 0 else 0.0

        return VideoMetadata(
            width=width,
            height=height,
            fps=fps,
            total_frames=total_frames,
            duration_seconds=duration,
            codec=codec,
            source=str(source),
        )
    finally:
        cap.release()


def resize_frame(
    frame,
    width: int | None = None,
    height: int | None = None,
    interpolation: int = cv2.INTER_LINEAR,
):
    """
    Resize a frame while maintaining aspect ratio.

    If only one dimension is specified, the other is calculated
    automatically.
    """
    h, w = frame.shape[:2]

    if width is None and height is None:
        return frame

    if width is not None and height is not None:
        return cv2.resize(frame, (width, height), interpolation=interpolation)

    if width is not None:
        ratio = width / w
        new_h = int(h * ratio)
        return cv2.resize(frame, (width, new_h), interpolation=interpolation)

    # height is not None
    ratio = height / h
    new_w = int(w * ratio)
    return cv2.resize(frame, (new_w, height), interpolation=interpolation)
