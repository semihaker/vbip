"""
In-Memory Feature Store Driver.

High-throughput, low-latency storage for temporal state tracking.
"""

from __future__ import annotations

import threading
import time
from typing import Any, Dict

from loguru import logger

from vbip.feature_store.schemas import CoreFeatureUpdate


class MemoryFeatureDriver:
    """
    Thread-safe in-memory key-value store.
    
    Data structure:
    {
        "track": {
            "track_42": {
                "retail.dwell_time": {"value": 15.5, "timestamp": 123456.78},
                "factory.has_hard_hat": {"value": True, "timestamp": 123456.78}
            }
        },
        "zone": {
            ...
        }
    }
    """

    def __init__(self, ttl_seconds: float = 3600.0) -> None:
        self._store: Dict[str, Dict[str, Dict[str, Dict[str, Any]]]] = {}
        self._ttl = ttl_seconds
        self._lock = threading.RLock()
        logger.debug(f"MemoryFeatureDriver initialized with TTL={ttl_seconds}s.")

    def _ensure_entity_path(self, entity_type: str, entity_id: str) -> None:
        if entity_type not in self._store:
            self._store[entity_type] = {}
        if entity_id not in self._store[entity_type]:
            self._store[entity_type][entity_id] = {}

    def push(self, update: CoreFeatureUpdate) -> None:
        """Push a new feature value into the store."""
        with self._lock:
            self._ensure_entity_path(update.entity_type, update.entity_id)
            self._store[update.entity_type][update.entity_id][update.feature_id] = {
                "value": update.value,
                "timestamp": update.timestamp
            }

    def get(self, entity_type: str, entity_id: str, feature_id: str) -> Any | None:
        """Retrieve a specific feature value."""
        with self._lock:
            try:
                record = self._store[entity_type][entity_id][feature_id]
                # Check TTL
                if time.time() - record["timestamp"] > self._ttl:
                    return None
                return record["value"]
            except KeyError:
                return None

    def get_entity_features(self, entity_type: str, entity_id: str) -> Dict[str, Any]:
        """Retrieve all features for a specific entity."""
        with self._lock:
            try:
                records = self._store[entity_type][entity_id]
                now = time.time()
                # Filter out expired features
                return {
                    k: v["value"] 
                    for k, v in records.items() 
                    if now - v["timestamp"] <= self._ttl
                }
            except KeyError:
                return {}

    def cleanup(self) -> None:
        """Remove entities that have no fresh features."""
        with self._lock:
            now = time.time()
            for etype in list(self._store.keys()):
                for eid in list(self._store[etype].keys()):
                    # Remove expired features
                    features = self._store[etype][eid]
                    expired_keys = [
                        k for k, v in features.items() 
                        if now - v["timestamp"] > self._ttl
                    ]
                    for k in expired_keys:
                        del features[k]
                    
                    # Remove entity if empty
                    if not features:
                        del self._store[etype][eid]
