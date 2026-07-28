"""Unit tests for configuration loading."""

from app.core.settings import Settings


def test_settings_default_load():
    settings = Settings()
    assert settings.app.name == "VBIP Behavior Analysis Platform"
    assert settings.api.port == 8000


def test_settings_env_override(monkeypatch):
    monkeypatch.setenv("VBIP_API__PORT", "9000")
    monkeypatch.setenv("VBIP_GPU__DEVICE", "cpu")
    settings = Settings()
    assert settings.api.port == 9000
    assert settings.gpu.device == "cpu"
