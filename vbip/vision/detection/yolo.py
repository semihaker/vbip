"""
Concrete YOLO Detector wrapper using ultralytics.
"""

from __future__ import annotations

from typing import List

from loguru import logger

from vbip.feature_store.schemas import BoundingBox
from vbip.pipelines.frame_processing import FrameContainer
from vbip.vision.interfaces import BaseDetector
from vbip.vision.schemas import DetectionResult


class YOLODetector(BaseDetector):
    """
    Wrapper around Ultralytics YOLOv8/v10/v11 models.
    Supports automatic device selection (CUDA/MPS/CPU).
    """

    def __init__(
        self, model_path: str = "yolov8n.pt", conf_thresh: float = 0.25, device: str = "auto"
    ) -> None:
        self.model_path = model_path
        self.conf_thresh = conf_thresh
        self.device = self._resolve_device(device)
        self.model = None

    def _resolve_device(self, requested_device: str) -> str:
        """Resolve 'auto' to the best available hardware accelerator."""
        import torch

        if requested_device != "auto":
            return requested_device

        if torch.cuda.is_available():
            return "cuda:0"
        if hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
            return "mps"
        return "cpu"

    def load_model(self) -> None:
        """Load the YOLO model weights via ultralytics."""
        try:
            from ultralytics import YOLO

            logger.info(f"Loading YOLO model {self.model_path} on {self.device}...")
            self.model = YOLO(self.model_path)
            # Warmup
            self.model(
                source="https://ultralytics.com/images/bus.jpg",
                device=self.device,
                verbose=False,
            )
            logger.info("YOLO model loaded and warmed up.")
        except ImportError:
            logger.error("ultralytics package is not installed.")
            raise

    def _parse_results(self, results: list) -> List[DetectionResult]:
        """Convert ultralytics result object to VBIP schemas."""
        detections = []
        if not results:
            return detections

        # ultralytics returns a list of Results objects (one per frame)
        result = results[0]
        boxes = result.boxes

        if boxes is None:
            return detections

        for box in boxes:
            conf = float(box.conf[0])
            if conf < self.conf_thresh:
                continue

            cls_id = int(box.cls[0])
            cls_name = result.names[cls_id]
            x1, y1, x2, y2 = box.xyxy[0].tolist()

            det = DetectionResult(
                bbox=BoundingBox(x1=x1, y1=y1, x2=x2, y2=y2, confidence=conf),
                class_id=cls_id,
                class_name=cls_name,
            )
            detections.append(det)

        return detections

    def detect(self, frame: FrameContainer) -> List[DetectionResult]:
        """Perform inference on a single frame."""
        if self.model is None:
            raise RuntimeError("Model not loaded. Call load_model() first.")

        # Ultralytics model call
        results = self.model(
            source=frame.image,
            device=self.device,
            verbose=False,
            conf=self.conf_thresh,
        )

        return self._parse_results(results)

    def detect_batch(self, frames: List[FrameContainer]) -> List[List[DetectionResult]]:
        """Perform batched inference."""
        if self.model is None:
            raise RuntimeError("Model not loaded. Call load_model() first.")

        images = [f.image for f in frames]
        
        results = self.model(
            source=images,
            device=self.device,
            verbose=False,
            conf=self.conf_thresh,
        )

        batch_detections = []
        for result in results:
            batch_detections.append(self._parse_results([result]))

        return batch_detections
