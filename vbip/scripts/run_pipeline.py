"""
Run the standalone video analysis pipeline.

Usage:
    python -m scripts.run_pipeline [--source 0]
"""

from __future__ import annotations

import argparse
import sys
import time

from loguru import logger

from app.core.container import Container
from app.core.settings import get_settings
from app.pipelines.queue_manager import QueueManager
from app.pipelines.video_pipeline import VideoPipeline
from app.utils.gpu import get_device, set_memory_fraction
from app.utils.logging import setup_logging


def main() -> None:
    """Run the pipeline orchestrator."""
    parser = argparse.ArgumentParser(description="Run VBIP Pipeline")
    parser.add_argument("--source", type=str, help="Video source (0 for webcam)")
    args = parser.parse_args()

    settings = get_settings()

    # Override source from CLI if provided
    if args.source is not None:
        if args.source.isdigit():
            settings.video.source = int(args.source)
        else:
            settings.video.source = args.source

    setup_logging(settings)
    logger.info("Starting standalone pipeline...")

    # GPU Setup
    device = get_device(settings.gpu.device)
    logger.info("Selected inference device: {}", device)
    set_memory_fraction(settings.gpu.memory_fraction)

    # Initialize Container
    container = Container(settings)
    container.wire()

    # Initialize Pipeline (Stub)
    queue_manager = QueueManager(settings.pipeline.queue_maxsize)
    pipeline = VideoPipeline(settings, queue_manager)

    try:
        pipeline.start()
        # Keep main thread alive
        while pipeline.is_running:
            time.sleep(1)
    except KeyboardInterrupt:
        logger.info("Interrupted by user.")
    finally:
        pipeline.stop()
        sys.exit(0)


if __name__ == "__main__":
    main()
