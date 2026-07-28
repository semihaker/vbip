"""
Pydantic-based application settings.

Settings are loaded in the following priority (highest wins):

1. Environment variables (prefix ``VBIP_``)
2. ``.env`` file
3. ``configs/config.yaml``
4. Defaults defined here

GPU auto-detection is performed once at import time.
"""

from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path
from typing import Any

import yaml
from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


# ──────────────────────────────────────────────
# Nested configuration models
# ──────────────────────────────────────────────

class AppConfig(BaseModel):
    """General application metadata."""

    name: str = "VBIP Behavior Analysis Platform"
    version: str = "0.1.0"
    env: str = "development"
    debug: bool = True


class LoggingConfig(BaseModel):
    """Loguru logging configuration."""

    level: str = "INFO"
    format: str = (
        "{time:YYYY-MM-DD HH:mm:ss.SSS} | {level:<8} | "
        "{name}:{function}:{line} | {message}"
    )
    dir: str = "./logs"
    rotation: str = "1 day"
    retention: str = "30 days"
    compression: str = "zip"
    serialize: bool = False
    enqueue: bool = True


class VideoConfig(BaseModel):
    """Video input configuration."""

    source: str | int = 0
    width: int = 1920
    height: int = 1080
    fps: int = 30
    buffer_size: int = 128
    reconnect_delay: float = 5.0
    max_reconnect_attempts: int = 10


class DetectionConfig(BaseModel):
    """Object detection configuration."""

    model: str = "yolov8n.pt"
    confidence: float = 0.5
    iou_threshold: float = 0.45
    classes: list[int] = Field(default_factory=lambda: [0])
    img_size: int = 640
    half_precision: bool = False
    max_detections: int = 50


class TrackingConfig(BaseModel):
    """Multi-object tracking configuration."""

    algorithm: str = "deepsort"
    max_age: int = 30
    min_hits: int = 3
    iou_threshold: float = 0.3
    max_cosine_distance: float = 0.4
    nn_budget: int = 100
    embedder: str = "mobilenet"


class PoseConfig(BaseModel):
    """Pose estimation configuration."""

    enabled: bool = True
    model: str = "mediapipe"
    confidence: float = 0.5
    min_tracking_confidence: float = 0.5
    num_poses: int = 10
    smooth_landmarks: bool = True


class HandsConfig(BaseModel):
    """Hand detection configuration."""

    enabled: bool = True
    model: str = "mediapipe"
    confidence: float = 0.5
    min_tracking_confidence: float = 0.5
    max_hands: int = 20
    smooth_landmarks: bool = True


class BehaviorConfig(BaseModel):
    """Behavior analysis configuration."""

    enabled: bool = True
    window_size: int = 90
    min_confidence: float = 0.6
    event_cooldown: int = 30
    zones_enabled: bool = False
    zones: list[Any] = Field(default_factory=list)


class RiskThresholds(BaseModel):
    """Risk level thresholds."""

    low: float = 0.25
    medium: float = 0.50
    high: float = 0.75


class RiskWeights(BaseModel):
    """Risk factor weights."""

    pose_anomaly: float = 0.30
    hand_activity: float = 0.25
    movement_pattern: float = 0.20
    dwell_time: float = 0.15
    zone_violation: float = 0.10


class RiskConfig(BaseModel):
    """Risk engine configuration."""

    enabled: bool = True
    model_type: str = "rule_based"
    ml_model_path: str | None = None
    update_interval: int = 15
    decay_rate: float = 0.95
    thresholds: RiskThresholds = Field(default_factory=RiskThresholds)
    weights: RiskWeights = Field(default_factory=RiskWeights)


class DatabaseConfig(BaseModel):
    """Database configuration."""

    url: str = "sqlite:///./vbip.db"
    echo: bool = False
    pool_size: int = 5
    max_overflow: int = 10
    pool_timeout: int = 30
    pool_recycle: int = 1800


class APIConfig(BaseModel):
    """FastAPI configuration."""

    host: str = "0.0.0.0"
    port: int = 8000
    workers: int = 1
    reload: bool = True
    cors_origins: list[str] = Field(
        default_factory=lambda: ["http://localhost:8501", "http://localhost:3000"]
    )
    api_key: str = "changeme-generate-a-secure-key"
    rate_limit: int = 100


class DashboardConfig(BaseModel):
    """Streamlit dashboard configuration."""

    host: str = "0.0.0.0"
    port: int = 8501
    theme: str = "dark"
    refresh_interval: float = 1.0
    max_display_tracks: int = 50


class GPUConfig(BaseModel):
    """GPU / device configuration."""

    device: str = "auto"
    memory_fraction: float = 0.8
    benchmark: bool = True


class PipelineConfig(BaseModel):
    """Pipeline threading configuration."""

    num_workers: int = 4
    queue_maxsize: int = 256
    batch_size: int = 1
    skip_frames: int = 0
    warmup_frames: int = 10


# ──────────────────────────────────────────────
# Root Settings
# ──────────────────────────────────────────────

def _load_yaml_config() -> dict[str, Any]:
    """Load configuration from YAML file if it exists."""
    config_paths = [
        Path("configs/config.yaml"),
        Path("configs/config.yml"),
        Path("config.yaml"),
    ]
    for path in config_paths:
        if path.exists():
            with path.open("r", encoding="utf-8") as fh:
                data = yaml.safe_load(fh)
                return data if isinstance(data, dict) else {}
    return {}


class Settings(BaseSettings):
    """
    Root application settings.

    Loads from environment variables (``VBIP_`` prefix), ``.env``
    file, and ``configs/config.yaml``.
    """

    model_config = SettingsConfigDict(
        env_prefix="VBIP_",
        env_file=".env",
        env_file_encoding="utf-8",
        env_nested_delimiter="__",
        case_sensitive=False,
        extra="ignore",
    )

    app: AppConfig = Field(default_factory=AppConfig)
    logging: LoggingConfig = Field(default_factory=LoggingConfig)
    video: VideoConfig = Field(default_factory=VideoConfig)
    detection: DetectionConfig = Field(default_factory=DetectionConfig)
    tracking: TrackingConfig = Field(default_factory=TrackingConfig)
    pose: PoseConfig = Field(default_factory=PoseConfig)
    hands: HandsConfig = Field(default_factory=HandsConfig)
    behavior: BehaviorConfig = Field(default_factory=BehaviorConfig)
    risk: RiskConfig = Field(default_factory=RiskConfig)
    database: DatabaseConfig = Field(default_factory=DatabaseConfig)
    api: APIConfig = Field(default_factory=APIConfig)
    dashboard: DashboardConfig = Field(default_factory=DashboardConfig)
    gpu: GPUConfig = Field(default_factory=GPUConfig)
    pipeline: PipelineConfig = Field(default_factory=PipelineConfig)

    def __init__(self, **kwargs: Any) -> None:
        yaml_data = _load_yaml_config()
        # YAML values are base; kwargs (env vars) override
        merged = {**yaml_data, **kwargs}
        super().__init__(**merged)


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """
    Return the singleton application settings instance.

    The result is cached — call ``get_settings.cache_clear()`` in tests
    to force reload.
    """
    return Settings()


def get_project_root() -> Path:
    """Return the project root directory (where ``pyproject.toml`` lives)."""
    current = Path(__file__).resolve()
    for parent in current.parents:
        if (parent / "pyproject.toml").exists():
            return parent
    return Path.cwd()
