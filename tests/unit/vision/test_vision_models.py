"""Unit tests for vision schemas and data contracts."""

import pytest
from pydantic import ValidationError

from vbip.feature_store.schemas import BoundingBox, Point
from vbip.vision.schemas import DetectionResult, PersonPose, PoseKeypoint


def test_bounding_box_validation():
    # Valid box
    bbox = BoundingBox(x1=0, y1=0, x2=100, y2=100, confidence=0.9)
    assert bbox.x1 == 0
    assert bbox.confidence == 0.9

    # Invalid confidence
    with pytest.raises(ValidationError):
        BoundingBox(x1=0, y1=0, x2=100, y2=100, confidence=1.5)


def test_detection_result():
    bbox = BoundingBox(x1=10, y1=10, x2=50, y2=50, confidence=0.8)
    det = DetectionResult(bbox=bbox, class_id=0, class_name="person")
    
    assert det.class_name == "person"
    assert det.bbox.x1 == 10


def test_pose_models():
    kp = PoseKeypoint(point=Point(x=15, y=25), confidence=0.95, name="nose")
    pose = PersonPose(track_id="track_1", keypoints=[kp], overall_confidence=0.95)
    
    assert pose.track_id == "track_1"
    assert pose.keypoints[0].name == "nose"
