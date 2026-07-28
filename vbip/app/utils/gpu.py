"""
GPU detection and management utilities.

Provides automatic CUDA detection, memory monitoring, and device
selection with graceful CPU fallback.
"""

from __future__ import annotations

from dataclasses import dataclass

from loguru import logger

from app.core.constants import DeviceType
from app.core.exceptions import GPUError


@dataclass(frozen=True)
class GPUInfo:
    """Information about a detected GPU device."""

    index: int
    name: str
    total_memory_mb: float
    free_memory_mb: float
    used_memory_mb: float
    utilization_percent: float


def is_cuda_available() -> bool:
    """Check if CUDA is available without importing torch at module level."""
    try:
        import torch

        return torch.cuda.is_available()
    except ImportError:
        logger.warning("PyTorch not installed — CUDA not available.")
        return False


def get_device(preferred: str = "auto") -> str:
    """
    Determine the compute device to use.

    Args:
        preferred: ``"auto"``, ``"cpu"``, ``"cuda"``, or ``"cuda:N"``.

    Returns:
        A device string suitable for ``torch.device()``.
    """
    if preferred == "cpu":
        logger.info("Device: CPU (explicitly selected).")
        return DeviceType.CPU

    if preferred.startswith("cuda"):
        if is_cuda_available():
            logger.info("Device: {} (explicitly selected).", preferred)
            return preferred
        logger.warning("CUDA requested but not available — falling back to CPU.")
        return DeviceType.CPU

    # auto
    if is_cuda_available():
        logger.info("Device: CUDA (auto-detected).")
        return DeviceType.CUDA

    logger.info("Device: CPU (no CUDA detected).")
    return DeviceType.CPU


def get_gpu_info() -> list[GPUInfo]:
    """
    Retrieve information about all available GPUs.

    Returns an empty list if no GPUs are detected.
    """
    if not is_cuda_available():
        return []

    try:
        import torch

        infos: list[GPUInfo] = []
        for i in range(torch.cuda.device_count()):
            props = torch.cuda.get_device_properties(i)
            total = props.total_mem / (1024**2)
            reserved = torch.cuda.memory_reserved(i) / (1024**2)
            allocated = torch.cuda.memory_allocated(i) / (1024**2)
            free = total - reserved

            infos.append(
                GPUInfo(
                    index=i,
                    name=props.name,
                    total_memory_mb=total,
                    free_memory_mb=free,
                    used_memory_mb=allocated,
                    utilization_percent=(allocated / total) * 100 if total > 0 else 0,
                )
            )
        return infos
    except Exception as exc:
        logger.error("Failed to query GPU info: {}", exc)
        raise GPUError(f"GPU info query failed: {exc}") from exc


def set_memory_fraction(fraction: float = 0.8) -> None:
    """
    Limit GPU memory usage to a fraction of total available.

    Args:
        fraction: Maximum fraction in ``(0, 1]``.
    """
    if not is_cuda_available():
        return

    try:
        import torch

        for i in range(torch.cuda.device_count()):
            total = torch.cuda.get_device_properties(i).total_mem
            limit = int(total * fraction)
            torch.cuda.set_per_process_memory_fraction(fraction, i)
            logger.info(
                "GPU {} memory limited to {:.0f}% ({:.0f} MB)",
                i,
                fraction * 100,
                limit / (1024**2),
            )
    except Exception as exc:
        logger.warning("Failed to set GPU memory fraction: {}", exc)


def release_gpu_memory() -> None:
    """Free cached GPU memory."""
    if not is_cuda_available():
        return

    try:
        import torch

        torch.cuda.empty_cache()
        logger.debug("GPU memory cache cleared.")
    except Exception as exc:
        logger.warning("Failed to release GPU memory: {}", exc)
