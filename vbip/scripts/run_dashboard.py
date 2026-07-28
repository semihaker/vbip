"""
Run the Streamlit dashboard.

Usage:
    python -m scripts.run_dashboard
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path
from typing import NoReturn

from loguru import logger

from app.core.settings import get_settings


def main() -> NoReturn:
    """Launch the Streamlit dashboard process."""
    settings = get_settings()
    root_dir = Path(__file__).resolve().parents[1]
    dashboard_app = root_dir / "app" / "dashboard" / "app.py"

    if not dashboard_app.exists():
        logger.error("Dashboard app not found at {}", dashboard_app)
        sys.exit(1)

    cmd = [
        sys.executable,
        "-m",
        "streamlit",
        "run",
        str(dashboard_app),
        "--server.port",
        str(settings.dashboard.port),
        "--server.address",
        settings.dashboard.host,
        "--theme.base",
        settings.dashboard.theme,
    ]

    logger.info("Starting dashboard: {}", " ".join(cmd))
    try:
        sys.exit(subprocess.call(cmd, cwd=root_dir))
    except KeyboardInterrupt:
        logger.info("Dashboard stopped.")
        sys.exit(0)


if __name__ == "__main__":
    main()
