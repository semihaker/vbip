"""
Frame Processing.

High-throughput video reading and metadata enrichment.
"""

from __future__ import annotations

import time
from typing import Iterator

import cv2
import numpy as np
from loguru import logger
from pydantic import BaseModel, ConfigDict


class FrameContainer(BaseModel):
    """
    Rich wrapper around a numpy frame array, including metadata.
    Note: arbitrary_types_allowed is required for numpy arrays in Pydantic.
    """
    model_config = ConfigDict(arbitrary_types_allowed=True)
    
    frame_id: int
    timestamp: float
    image: np.ndarray
    original_width: int
    original_height: int
    source_fps: float


class AdaptiveFPSSampler:
    """
    Samles frames at a target FPS to prevent pipeline overload.
    """

    def __init__(self, target_fps: float):
        self.target_fps = target_fps
        self.interval = 1.0 / target_fps
        self.last_sample_time = 0.0

    def should_sample(self, current_time: float) -> bool:
        """Determine if a frame should be processed based on target FPS."""
        if current_time - self.last_sample_time >= self.interval:
            self.last_sample_time = current_time
            return True
        return False


class VideoReader:
    """
    High-throughput video reader using OpenCV.
    """

    def __init__(self, source: str | int):
        self.source = source
        self.cap = cv2.VideoCapture(source)
        if not self.cap.isOpened():
            raise ValueError(f"Failed to open video source: {source}")
            
        self.width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        self.fps = self.cap.get(cv2.CAP_PROP_FPS) or 30.0
        logger.info(f"Opened video source {source}: {self.width}x{self.height} @ {self.fps} FPS")

    def read_frames(self, target_fps: float | None = None) -> Iterator[FrameContainer]:
        """
        Yield frames as FrameContainers.
        Applies adaptive FPS sampling if target_fps is provided.
        """
        sampler = AdaptiveFPSSampler(target_fps) if target_fps else None
        frame_id = 0
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                logger.info("End of video stream.")
                break
                
            current_time = time.time()
            
            # Apply FPS sampling
            if sampler and not sampler.should_sample(current_time):
                continue
                
            yield FrameContainer(
                frame_id=frame_id,
                timestamp=current_time,
                image=frame,
                original_width=self.width,
                original_height=self.height,
                source_fps=self.fps
            )
            frame_id += 1

    def release(self) -> None:
        """Release video capture resources."""
        self.cap.release()
