"""
Structured logging setup using Loguru.

Features:
    - Daily log rotation
    - Configurable retention
    - Thread-safe (enqueue=True)
    - Structured JSON output (optional)
    - Intercepts stdlib ``logging`` for library compatibility
"""

from __future__ import annotations

import logging
import sys
from pathlib import Path
from typing import TYPE_CHECKING

from loguru import logger

if TYPE_CHECKING:
    from app.core.settings import Settings


class InterceptHandler(logging.Handler):
    """
    Redirect stdlib ``logging`` calls to Loguru.

    Ensures that third-party libraries (uvicorn, sqlalchemy, etc.)
    also use the structured Loguru sink.
    """

    def emit(self, record: logging.LogRecord) -> None:
        # Get the corresponding Loguru level
        try:
            level = logger.level(record.levelname).name
        except ValueError:
            level = record.levelno

        # Find the caller
        frame, depth = sys._getframe(6), 6
        while frame and frame.f_code.co_filename == logging.__file__:
            frame = frame.f_back
            depth += 1

        logger.opt(depth=depth, exception=record.exc_info).log(level, record.getMessage())


def setup_logging(settings: Settings) -> None:
    """
    Configure Loguru with the application settings.

    Args:
        settings: Application settings containing logging config.
    """
    log_cfg = settings.logging

    # Create log directory
    log_dir = Path(log_cfg.dir)
    log_dir.mkdir(parents=True, exist_ok=True)

    # Remove default handler
    logger.remove()

    # Console handler (stderr)
    logger.add(
        sys.stderr,
        level=log_cfg.level,
        format=log_cfg.format,
        colorize=True,
        enqueue=log_cfg.enqueue,
    )

    # File handler with rotation
    logger.add(
        str(log_dir / "vbip_{time:YYYY-MM-DD}.log"),
        level=log_cfg.level,
        format=log_cfg.format,
        rotation=log_cfg.rotation,
        retention=log_cfg.retention,
        compression=log_cfg.compression,
        serialize=log_cfg.serialize,
        enqueue=log_cfg.enqueue,
        encoding="utf-8",
    )

    # Error-only log file
    logger.add(
        str(log_dir / "errors_{time:YYYY-MM-DD}.log"),
        level="ERROR",
        format=log_cfg.format,
        rotation=log_cfg.rotation,
        retention=log_cfg.retention,
        compression=log_cfg.compression,
        enqueue=log_cfg.enqueue,
        encoding="utf-8",
    )

    # Intercept stdlib logging
    logging.basicConfig(handlers=[InterceptHandler()], level=0, force=True)

    # Silence noisy loggers
    for noisy in ("uvicorn.access", "watchfiles.main"):
        logging.getLogger(noisy).setLevel(logging.WARNING)

    logger.info("Logging initialised [level={}, dir={}]", log_cfg.level, log_cfg.dir)
