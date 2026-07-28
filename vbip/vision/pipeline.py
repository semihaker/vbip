"""
Vision Pipeline Orchestrator.
"""

from __future__ import annotations

import time
from typing import Iterator

from loguru import logger

from vbip.pipelines.frame_processing import FrameContainer
from vbip.vision.interfaces import BaseDetector, BasePoseEstimator, BaseTracker


class VisionPipelineManager:
    """
    Orchestrates the sequential vision inference pipeline:
    Detection -> Tracking -> Pose Estimation.
    """

    def __init__(
        self,
        detector: BaseDetector,
        tracker: BaseTracker,
        pose_estimator: BasePoseEstimator | None = None,
    ) -> None:
        self.detector = detector
        self.tracker = tracker
        self.pose_estimator = pose_estimator

    def initialize(self) -> None:
        """Initialize and load all configured vision models."""
        logger.info("Initializing Vision Pipeline models...")
        self.detector.load_model()
        if self.pose_estimator:
            self.pose_estimator.load_model()
        logger.info("Vision Pipeline initialization complete.")

    def process_stream(
        self, frame_stream: Iterator[FrameContainer]
    ) -> Iterator[FrameContainer]:
        """
        Consume a stream of frames, process them sequentially,
        and yield metadata-enriched frames.
        """
        for frame in frame_stream:
            start_time = time.perf_counter()

            # 1. Detection
            detections = self.detector.detect(frame)

            # 2. Tracking
            tracks = self.tracker.update(frame, detections)

            # 3. Pose Estimation (Optional)
            poses = []
            if self.pose_estimator:
                poses = self.pose_estimator.estimate(frame, tracks)

            elapsed_ms = (time.perf_counter() - start_time) * 1000

            # Enrich FrameContainer metadata with results
            frame.metadata["vision"] = {
                "detections": [d.model_dump() for d in detections],
                "tracks": [t.model_dump() for t in tracks],
                "poses": [p.model_dump() for p in poses],
                "inference_time_ms": elapsed_ms,
            }

            logger.debug(
                f"Frame {frame.frame_id}: {len(tracks)} tracks, "
                f"{len(poses)} poses, {elapsed_ms:.1f}ms"
            )

            yield frame

    def reset(self) -> None:
        """Reset stateful components (like trackers)."""
        self.tracker.reset()
