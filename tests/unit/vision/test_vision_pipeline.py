"""Unit tests for Vision Pipeline Manager."""

import numpy as np

from vbip.feature_store.schemas import BoundingBox
from vbip.pipelines.frame_processing import FrameContainer
from vbip.vision.interfaces import BaseDetector, BasePoseEstimator, BaseTracker
from vbip.vision.pipeline import VisionPipelineManager
from vbip.vision.schemas import DetectionResult, PersonPose, TrackResult


class MockDetector(BaseDetector):
    def load_model(self): pass
    def detect(self, frame):
        return [
            DetectionResult(
                bbox=BoundingBox(x1=0, y1=0, x2=10, y2=10, confidence=0.9),
                class_id=0, class_name="person"
            )
        ]
    def detect_batch(self, frames): return []

class MockTracker(BaseTracker):
    def update(self, frame, detections):
        return [
            TrackResult(
                track_id="t1", bbox=d.bbox, class_id=d.class_id, 
                class_name=d.class_name, is_active=True
            ) for d in detections
        ]
    def reset(self): pass


def test_vision_pipeline_flow():
    detector = MockDetector()
    tracker = MockTracker()
    pipeline = VisionPipelineManager(detector, tracker)
    pipeline.initialize()

    frame = FrameContainer(
        frame_id=0, timestamp=0.0, image=np.zeros((10,10,3)), 
        original_width=10, original_height=10, source_fps=30
    )
    
    stream = pipeline.process_stream(iter([frame]))
    processed = next(stream)
    
    assert "vision" in processed.metadata
    assert len(processed.metadata["vision"]["detections"]) == 1
    assert processed.metadata["vision"]["tracks"][0]["track_id"] == "t1"
