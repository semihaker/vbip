"""
Pytest fixtures and configuration.
"""

import os
from pathlib import Path

import numpy as np
import pytest

from app.core.settings import Settings


@pytest.fixture
def mock_settings() -> Settings:
    """Return a Settings instance with test overrides."""
    os.environ["VBIP_DATABASE__URL"] = "sqlite:///:memory:"
    return Settings(
        app={"env": "testing", "debug": True},
        database={"url": "sqlite:///:memory:", "echo": False},
        gpu={"device": "cpu"},
    )


@pytest.fixture
def temp_dir(tmp_path: Path) -> Path:
    """Return a temporary directory path."""
    return tmp_path


@pytest.fixture
def dummy_frame() -> np.ndarray:
    """Return a dummy 640x480 BGR image array."""
    return np.zeros((480, 640, 3), dtype=np.uint8)
