"""
AI Retail Behavior Analysis Platform — Application Entry Point.

This module bootstraps the entire application: configuration, logging,
dependency injection, and the main video analysis pipeline.
"""

from __future__ import annotations

import asyncio
import signal
import sys
from typing import TYPE_CHECKING

from loguru import logger

if TYPE_CHECKING:
    pass

from app.core.container import Container
from app.core.settings import get_settings
from app.utils.logging import setup_logging


def _handle_shutdown(signum: int, frame: object) -> None:
    """Graceful shutdown handler for SIGINT / SIGTERM."""
    logger.info("Received shutdown signal ({}). Cleaning up...", signal.Signals(signum).name)
    sys.exit(0)


def setup_signal_handlers() -> None:
    """Register OS signal handlers for graceful shutdown."""
    signal.signal(signal.SIGINT, _handle_shutdown)
    signal.signal(signal.SIGTERM, _handle_shutdown)


async def startup() -> None:
    """Initialize all application components."""
    settings = get_settings()
    setup_logging(settings)
    logger.info(
        "Starting {} v{} [env={}]",
        settings.app.name,
        settings.app.version,
        settings.app.env,
    )

    # Initialize dependency injection container
    container = Container(settings)
    container.wire()
    logger.info("Dependency injection container wired successfully.")

    # TODO: [Part 2] Initialize video pipeline
    # TODO: [Part 2] Initialize detection service
    # TODO: [Part 2] Initialize tracking service
    # TODO: [Part 2] Initialize pose estimation service
    # TODO: [Part 2] Initialize hand detection service
    # TODO: [Part 2] Initialize behavior analysis service
    # TODO: [Part 2] Initialize risk engine
    # TODO: [Part 2] Initialize database connection
    # TODO: [Part 2] Start pipeline threads

    logger.info("Application startup complete.")


async def shutdown() -> None:
    """Tear down all application components."""
    logger.info("Shutting down application...")

    # TODO: [Part 2] Stop pipeline threads
    # TODO: [Part 2] Flush database connections
    # TODO: [Part 2] Release GPU resources
    # TODO: [Part 2] Close video sources

    logger.info("Application shutdown complete.")


def main() -> None:
    """Main entry point."""
    setup_signal_handlers()
    try:
        asyncio.run(startup())
    except KeyboardInterrupt:
        logger.info("Interrupted by user.")
    except Exception as exc:
        logger.critical("Fatal error during startup: {}", exc)
        sys.exit(1)
    finally:
        asyncio.run(shutdown())


if __name__ == "__main__":
    main()
