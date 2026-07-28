"""
Video service.

Manages video source lifecycle, frame reading, and buffering.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from loguru import logger

from app.core.exceptions import VideoError
from app.utils.decorators import log_execution, retry

if TYPE_CHECKING:
    from app.core.interfaces import IVideoSource
    from app.core.settings import VideoConfig
    from app.models.domain.frame import FrameData


class VideoService:
    """
    Application service for video input management.

    Wraps an ``IVideoSource`` implementation with retry logic,
    reconnection, and structured logging.
    """

    def __init__(self, source: IVideoSource, config: VideoConfig) -> None:
        self._source = source
        self._config = config
        self._frame_count: int = 0
        self._is_running: bool = False

    @retry(max_attempts=3, delay=2.0, exceptions=(VideoError,))
    def start(self) -> None:
        """Open the video source with retry logic."""
        logger.info("Starting video service...")
        self._source.open()
        self._is_running = True
        logger.info(
            "Video source opened: {}x{} @ {:.1f} FPS",
            *self._source.get_frame_size(),
            self._source.get_fps(),
        )

    def stop(self) -> None:
        """Release the video source."""
        self._is_running = False
        self._source.release()
        logger.info("Video service stopped after {} frames.", self._frame_count)

    @log_execution
    def read_frame(self) -> FrameData | None:
        """Read the next frame from the video source."""
        if not self._is_running:
            return None

        frame = self._source.read()
        if frame is not None:
            self._frame_count += 1
        return frame

    @property
    def is_running(self) -> bool:
        """Whether the video service is actively reading."""
        return self._is_running

    @property
    def frame_count(self) -> int:
        """Total frames read so far."""
        return self._frame_count

    # TODO: [Part 2] Implement reconnection logic for RTSP streams
    # TODO: [Part 2] Implement frame skipping for performance
