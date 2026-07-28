"""
Database setup script.

Creates all tables and optionally seeds initial data.

Usage:
    python -m scripts.setup_db
"""

from __future__ import annotations

import sys

from loguru import logger

from app.core.settings import get_settings
from app.database.engine import DatabaseEngine
from app.utils.logging import setup_logging


def main() -> None:
    """Initialize the database schema."""
    settings = get_settings()
    setup_logging(settings)

    logger.info("Initializing database: {}", settings.database.url)

    db = DatabaseEngine(settings)
    try:
        db.init()
        logger.info("Database setup completed successfully.")
    except Exception as exc:
        logger.critical("Database setup failed: {}", exc)
        sys.exit(1)


if __name__ == "__main__":
    main()
