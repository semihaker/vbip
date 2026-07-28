"""
Dataset Discovery Engine.

Scans local and remote sources to locate and validate external datasets.
"""

from __future__ import annotations

import os
from pathlib import Path

from loguru import logger


class DatasetDiscoveryEngine:
    """
    Locates datasets across various local directories.
    """

    def __init__(self, search_paths: list[str]) -> None:
        self.search_paths = [Path(p) for p in search_paths]
        logger.debug(f"DatasetDiscoveryEngine initialized with paths: {self.search_paths}")

    def discover(self) -> dict[str, Path]:
        """
        Scan paths for recognizable dataset structures.
        Returns a dictionary mapping dataset names to their root paths.
        """
        datasets = {}
        for path in self.search_paths:
            if not path.exists() or not path.is_dir():
                continue
                
            for child in path.iterdir():
                if child.is_dir():
                    # Very simple heuristic: looking for common data folders
                    if (child / "images").exists() or (child / "annotations").exists():
                        datasets[child.name] = child
                        
        logger.info(f"Discovered {len(datasets)} datasets.")
        return datasets

    def validate_dataset(self, path: Path, required_files: list[str]) -> bool:
        """Validate if a dataset at path contains required files."""
        for file in required_files:
            if not (path / file).exists():
                logger.warning(f"Dataset at {path} missing required file: {file}")
                return False
        return True
