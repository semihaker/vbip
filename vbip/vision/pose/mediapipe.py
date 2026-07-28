"""
Concrete MediaPipe Pose Estimator wrapper.
"""

from __future__ import annotations

from typing import List

import numpy as np
from loguru import logger

from vbip.feature_store.schemas import Point
from vbip.pipelines.frame_processing import FrameContainer
from vbip.vision.interfaces import BasePoseEstimator
from vbip.vision.schemas import PersonPose, PoseKeypoint, TrackResult


class MediaPipePoseEstimator(BasePoseEstimator):
    """
    Wrapper around MediaPipe Pose for 2D/3D human body keypoints.
    """

    def __init__(
        self,
        min_detection_confidence: float = 0.5,
        min_tracking_confidence: float = 0.5,
        model_complexity: int = 1,
    ) -> None:
        self.min_detection_confidence = min_detection_confidence
        self.min_tracking_confidence = min_tracking_confidence
        self.model_complexity = model_complexity
        self.pose_model = None
        self.landmark_names = []

    def load_model(self) -> None:
        """Initialize the MediaPipe Pose model."""
        try:
            import mediapipe as mp

            self.mp_pose = mp.solutions.pose
            self.pose_model = self.mp_pose.Pose(
                static_image_mode=False,  # Video tracking mode
                model_complexity=self.model_complexity,
                enable_segmentation=False,
                min_detection_confidence=self.min_detection_confidence,
                min_tracking_confidence=self.min_tracking_confidence,
            )
            
            # Map MediaPipe landmark enums to strings
            self.landmark_names = [landmark.name for landmark in self.mp_pose.PoseLandmark]
            
            logger.info("MediaPipe Pose model loaded.")
        except ImportError:
            logger.error("mediapipe package is not installed.")
            self.pose_model = None

    def estimate(
        self, frame: FrameContainer, tracks: List[TrackResult]
    ) -> List[PersonPose]:
        """
        Estimate poses for the provided tracks.
        Since MediaPipe processes full images and finds the most prominent person,
        we must crop the image using the track bounding boxes.
        """
        if self.pose_model is None:
            logger.warning("MediaPipe not installed. Returning empty poses.")
            return []

        poses = []
        import cv2

        # Convert to RGB as MediaPipe expects RGB
        frame_rgb = cv2.cvtColor(frame.image, cv2.COLOR_BGR2RGB)
        img_h, img_w, _ = frame_rgb.shape

        for track in tracks:
            if track.class_name not in ("person", "pedestrian"):
                continue

            # Crop logic
            x1 = max(0, int(track.bbox.x1))
            y1 = max(0, int(track.bbox.y1))
            x2 = min(img_w, int(track.bbox.x2))
            y2 = min(img_h, int(track.bbox.y2))
            
            # Ensure valid crop
            if x2 - x1 < 10 or y2 - y1 < 10:
                continue

            crop = frame_rgb[y1:y2, x1:x2]
            
            # Run MediaPipe on the crop
            results = self.pose_model.process(crop)

            if results.pose_landmarks:
                crop_w = x2 - x1
                crop_h = y2 - y1
                keypoints = []
                
                # Convert normalized crop coordinates back to global frame coordinates
                for idx, lm in enumerate(results.pose_landmarks.landmark):
                    global_x = x1 + (lm.x * crop_w)
                    global_y = y1 + (lm.y * crop_h)
                    
                    keypoints.append(
                        PoseKeypoint(
                            point=Point(x=global_x, y=global_y),
                            confidence=lm.visibility,
                            name=self.landmark_names[idx].lower(),
                        )
                    )
                
                # Simple average confidence
                overall_conf = float(np.mean([kp.confidence for kp in keypoints]))
                
                poses.append(
                    PersonPose(
                        track_id=track.track_id,
                        keypoints=keypoints,
                        overall_confidence=overall_conf,
                    )
                )

        return poses
