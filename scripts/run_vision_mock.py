"""
Mock execution script to demonstrate the Vision Pipeline locally.

Usage:
    python -m scripts.run_vision_mock
"""

import numpy as np
from loguru import logger

from vbip.pipelines.frame_processing import FrameContainer
from vbip.vision.pipeline import VisionPipelineManager
from tests.unit.vision.test_vision_pipeline import MockDetector, MockTracker


def main():
    logger.info("Initializing mock vision pipeline...")
    pipeline = VisionPipelineManager(MockDetector(), MockTracker())
    pipeline.initialize()
    
    # Generate 5 dummy frames
    frames = [
        FrameContainer(
            frame_id=i, timestamp=float(i), image=np.zeros((480, 640, 3)), 
            original_width=640, original_height=480, source_fps=30
        ) for i in range(5)
    ]
    
    logger.info("Processing frames...")
    for frame in pipeline.process_stream(iter(frames)):
        meta = frame.metadata["vision"]
        logger.info(
            f"Processed Frame {frame.frame_id}: "
            f"{len(meta['tracks'])} tracks found. "
            f"Latency: {meta['inference_time_ms']:.2f}ms"
        )
        
    logger.info("Done.")


if __name__ == "__main__":
    main()
