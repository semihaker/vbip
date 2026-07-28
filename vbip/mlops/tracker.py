"""
Model, Veri ve Deney İzleme (Tracking) Servisi.

MLflow altyapısını kullanarak deneyleri, parametreleri ve metrikleri kaydeder.
Bağımlılıkları izole etmek için Abstract sınıf kullanır.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Dict

from loguru import logger


class BaseTracker(ABC):
    """MLOps izleme servisi için soyut arayüz."""

    @abstractmethod
    def start_run(self, run_name: str) -> None:
        """Yeni bir deney/çalışma başlatır."""
        pass

    @abstractmethod
    def end_run(self) -> None:
        """Mevcut çalışmayı sonlandırır."""
        pass

    @abstractmethod
    def log_param(self, key: str, value: Any) -> None:
        """Sistem parametrelerini (ör. FPS, model ağırlık dosyası) kaydeder."""
        pass

    @abstractmethod
    def log_metric(self, key: str, value: float, step: int | None = None) -> None:
        """Zamana bağlı metrikleri (ör. Risk skoru, inference süresi) kaydeder."""
        pass


class MLflowTracker(BaseTracker):
    """
    MLflow kütüphanesini sarmalayan somut izleme sınıfı.
    Eğer sistemde mlflow kurulu değilse log basıp işlemi pas geçer.
    """

    def __init__(self, tracking_uri: str = "sqlite:///mlruns.db", experiment_name: str = "vbip_core") -> None:
        self.tracking_uri = tracking_uri
        self.experiment_name = experiment_name
        self.is_active = False

        try:
            import mlflow
            mlflow.set_tracking_uri(self.tracking_uri)
            mlflow.set_experiment(self.experiment_name)
            self.mlflow = mlflow
            self.is_active = True
            logger.info(f"MLflow entegrasyonu aktif. URI: {self.tracking_uri}")
        except ImportError:
            logger.warning("MLflow yüklü değil. İzleme servisi devre dışı (stub) bırakıldı.")
            self.mlflow = None

    def start_run(self, run_name: str) -> None:
        if self.is_active:
            self.mlflow.start_run(run_name=run_name)
            logger.debug(f"MLflow Run başlatıldı: {run_name}")

    def end_run(self) -> None:
        if self.is_active:
            self.mlflow.end_run()
            logger.debug("MLflow Run sonlandırıldı.")

    def log_param(self, key: str, value: Any) -> None:
        if self.is_active:
            self.mlflow.log_param(key, value)

    def log_metric(self, key: str, value: float, step: int | None = None) -> None:
        if self.is_active:
            self.mlflow.log_metric(key, value, step=step)
