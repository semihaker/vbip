"""Unit tests for domain models."""

import numpy as np

from app.models.domain.detection import Detection, DetectionResult
from app.models.domain.track import TrackResult


def test_detection_result_properties():
    d1 = Detection(bbox=np.array([0, 0, 10, 10]), confidence=0.9, class_id=0)
    d2 = Detection(bbox=np.array([20, 20, 30, 30]), confidence=0.8, class_id=0)
    result = DetectionResult(detections=[d1, d2])

    assert result.count == 2
    assert result.bboxes.shape == (2, 4)
    assert result.confidences.shape == (2,)


def test_track_properties():
    track = TrackResult(
        track_id=1,
        bbox=np.array([10, 10, 20, 20], dtype=np.float32),
    )
    assert track.center == (15.0, 15.0)
    assert track.area == 100.0
