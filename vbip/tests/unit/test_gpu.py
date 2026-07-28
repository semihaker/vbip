"""Unit tests for GPU utilities."""

from app.core.constants import DeviceType
from app.utils.gpu import get_device


def test_get_device_explicit_cpu():
    assert get_device("cpu") == DeviceType.CPU


def test_get_device_explicit_cuda_fallback(monkeypatch):
    # Mock is_cuda_available to return False
    monkeypatch.setattr("app.utils.gpu.is_cuda_available", lambda: False)
    # Should fallback to CPU if CUDA is requested but not available
    assert get_device("cuda") == DeviceType.CPU
    assert get_device("auto") == DeviceType.CPU
