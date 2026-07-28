"""
Concrete DeepSORT Tracker wrapper.
"""

from __future__ import annotations

from typing import List

from loguru import logger

from vbip.feature_store.schemas import BoundingBox
from vbip.pipelines.frame_processing import FrameContainer
from vbip.vision.interfaces import BaseTracker
from vbip.vision.schemas import DetectionResult, TrackResult


class DeepSORTTracker(BaseTracker):
    """
    Wrapper around deep-sort-realtime package for MOT.
    """

    def __init__(
        self,
        max_age: int = 30,
        n_init: int = 3,
        nn_budget: int = 100,
        embedder: str = "mobilenet",
    ) -> None:
        self.max_age = max_age
        self.n_init = n_init
        self.nn_budget = nn_budget
        self.embedder = embedder
        self.tracker = None
        self._initialize_tracker()

    def _initialize_tracker(self) -> None:
        try:
            from deep_sort_realtime.deepsort_tracker import DeepSort

            self.tracker = DeepSort(
                max_age=self.max_age,
                n_init=self.n_init,
                nn_budget=self.nn_budget,
                embedder=self.embedder,
            )
            logger.debug(f"DeepSORT initialized with max_age={self.max_age}")
        except ImportError:
            logger.error("deep-sort-realtime package is not installed.")
            # Provide a fallback/stub if not installed during initial architecture build
            self.tracker = None

    def update(
        self, frame: FrameContainer, detections: List[DetectionResult]
    ) -> List[TrackResult]:
        """Update tracker with frame detections."""
        if self.tracker is None:
            logger.warning("DeepSORT not installed. Returning raw detections as tracks.")
            return self._stub_update(detections)

        # Convert VBIP schema to DeepSORT format: ([left,top,w,h], confidence, detection_class)
        bbs = []
        for det in detections:
            bbox = det.bbox
            w = bbox.x2 - bbox.x1
            h = bbox.y2 - bbox.y1
            bbs.append(
                (
                    [bbox.x1, bbox.y1, w, h],
                    bbox.confidence,
                    det.class_name,
                )
            )

        # Update DeepSORT
        tracks = self.tracker.update_tracks(bbs, frame=frame.image)

        # Convert back to VBIP TrackResult schema
        results = []
        for track in tracks:
            if not track.is_confirmed():
                continue
                
            ltrb = track.to_ltrb()
            class_name = track.get_det_class() or "unknown"
            
            # Map back to a class ID (in a real system, you'd maintain a bidirectional map)
            # Using hash as a simple fallback
            class_id = hash(class_name) % 100 
            
            results.append(
                TrackResult(
                    track_id=str(track.track_id),
                    bbox=BoundingBox(
                        x1=ltrb[0], y1=ltrb[1], x2=ltrb[2], y2=ltrb[3], confidence=1.0
                    ),
                    class_id=class_id,
                    class_name=class_name,
                    is_active=True,
                )
            )

        return results

    def _stub_update(self, detections: List[DetectionResult]) -> List[TrackResult]:
        """Fallback if deep-sort is missing."""
        return [
            TrackResult(
                track_id=f"stub_{i}",
                bbox=det.bbox,
                class_id=det.class_id,
                class_name=det.class_name,
                is_active=True,
            )
            for i, det in enumerate(detections)
        ]

    def reset(self) -> None:
        """Reset the tracker state."""
        if self.tracker:
            self.tracker.tracker.tracks.clear()
        logger.info("DeepSORT tracker reset.")
