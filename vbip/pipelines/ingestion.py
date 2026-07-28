"""
Dataset Ingestion.

Base connectors for standardizing external datasets into VBIP format.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Dict, List

from pydantic import BaseModel, ConfigDict, Field


class VBIPAnnotationFormat(BaseModel):
    """
    Standardized internal annotation format for VBIP.
    All external datasets (COCO, MOT17) must be converted to this.
    """
    model_config = ConfigDict(frozen=True)
    
    frame_id: int
    track_id: str | None = None
    category_id: int
    bbox: List[float] = Field(..., description="[x_min, y_min, width, height]")
    confidence: float = 1.0
    attributes: Dict[str, Any] = Field(default_factory=dict)


class BaseDatasetConnector(ABC):
    """
    Abstract Base Class for dataset connectors.
    """

    def __init__(self, dataset_path: str):
        self.dataset_path = dataset_path

    @abstractmethod
    def load(self) -> None:
        """Load the dataset annotations into memory."""
        pass

    @abstractmethod
    def get_annotations(self, frame_id: int) -> List[VBIPAnnotationFormat]:
        """Retrieve standardized annotations for a specific frame."""
        pass

    @abstractmethod
    def get_categories(self) -> Dict[int, str]:
        """Retrieve category mapping {id: name}."""
        pass


class COCOConnector(BaseDatasetConnector):
    """Connector for COCO format datasets."""

    def load(self) -> None:
        # TODO: Implement COCO JSON loading
        pass

    def get_annotations(self, frame_id: int) -> List[VBIPAnnotationFormat]:
        # TODO: Return COCO annotations mapped to VBIP format
        return []

    def get_categories(self) -> Dict[int, str]:
        return {}


class MOT17Connector(BaseDatasetConnector):
    """Connector for MOT17 format datasets."""

    def load(self) -> None:
        # TODO: Implement MOT17 txt loading
        pass

    def get_annotations(self, frame_id: int) -> List[VBIPAnnotationFormat]:
        # TODO: Return MOT annotations mapped to VBIP format
        return []

    def get_categories(self) -> Dict[int, str]:
        return {1: "pedestrian"}
