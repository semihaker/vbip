"""
Video analysis pipeline orchestrator.

Manages the full processing flow:
    Video → Frames → Detection → Tracking → Pose → Hands → Behavior → Risk

Each stage runs in its own thread, communicating via thread-safe queues.
"""

from __future__ import annotations

import threading
import time
from typing import TYPE_CHECKING

from loguru import logger

from app.core.constants import PipelineStatus
from app.core.interfaces import IPipeline

if TYPE_CHECKING:
    from app.core.settings import Settings
    from app.pipelines.queue_manager import QueueManager


class VideoPipeline(IPipeline):
    """
    Main video analysis pipeline orchestrator.

    Coordinates all processing stages using a thread pool and
    queue-based message passing.
    """

    def __init__(self, settings: Settings, queue_manager: QueueManager) -> None:
        self._settings = settings
        self._queue_manager = queue_manager
        self._status: PipelineStatus = PipelineStatus.IDLE
        self._threads: list[threading.Thread] = []
        self._stop_event = threading.Event()
        self._pause_event = threading.Event()
        self._pause_event.set()  # Start unpaused
        self._start_time: float | None = None
        self._frames_processed: int = 0

    def start(self) -> None:
        """Start all pipeline worker threads."""
        if self._status == PipelineStatus.RUNNING:
            logger.warning("Pipeline is already running.")
            return

        logger.info("Starting video analysis pipeline...")
        self._stop_event.clear()
        self._pause_event.set()
        self._start_time = time.monotonic()
        self._status = PipelineStatus.RUNNING

        # TODO: [Part 2] Start worker threads:
        # - Video reader thread
        # - Inference thread (detection + pose + hands)
        # - Tracking thread
        # - Behavior + Risk thread
        # - Database writer thread

        logger.info("Pipeline started with {} worker threads.", len(self._threads))

    def stop(self) -> None:
        """Stop all pipeline worker threads gracefully."""
        if self._status == PipelineStatus.STOPPED:
            return

        logger.info("Stopping video analysis pipeline...")
        self._stop_event.set()
        self._pause_event.set()  # Unpause so threads can exit

        # Wait for all threads to finish
        for thread in self._threads:
            thread.join(timeout=10.0)
            if thread.is_alive():
                logger.warning("Thread {} did not stop in time.", thread.name)

        self._threads.clear()
        self._queue_manager.clear_all()
        self._status = PipelineStatus.STOPPED

        elapsed = time.monotonic() - self._start_time if self._start_time else 0
        logger.info(
            "Pipeline stopped. Processed {} frames in {:.1f}s.",
            self._frames_processed,
            elapsed,
        )

    def pause(self) -> None:
        """Pause the pipeline."""
        if self._status != PipelineStatus.RUNNING:
            return
        self._pause_event.clear()
        self._status = PipelineStatus.PAUSED
        logger.info("Pipeline paused.")

    def resume(self) -> None:
        """Resume a paused pipeline."""
        if self._status != PipelineStatus.PAUSED:
            return
        self._pause_event.set()
        self._status = PipelineStatus.RUNNING
        logger.info("Pipeline resumed.")

    def get_status(self) -> str:
        """Return the current pipeline status."""
        return self._status.value

    @property
    def is_running(self) -> bool:
        return self._status == PipelineStatus.RUNNING

    @property
    def frames_processed(self) -> int:
        return self._frames_processed

    @property
    def uptime_seconds(self) -> float:
        if self._start_time is None:
            return 0.0
        return time.monotonic() - self._start_time
