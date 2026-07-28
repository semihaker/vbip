"""
Analytics aggregator.

Collects metrics from all pipeline stages and provides aggregate
statistics for dashboard and API consumption.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import TYPE_CHECKING

from loguru import logger

if TYPE_CHECKING:
    from app.services.analytics_service import AnalyticsSnapshot


class AnalyticsAggregator:
    """
    Aggregates pipeline metrics for reporting.

    Collects snapshots over time and provides trend data.
    """

    def __init__(self, max_history: int = 3600) -> None:
        self._max_history = max_history
        self._snapshots: list[AnalyticsSnapshot] = []
        logger.debug("AnalyticsAggregator created (max_history={}).", max_history)

    def add_snapshot(self, snapshot: AnalyticsSnapshot) -> None:
        """Add a new analytics snapshot."""
        self._snapshots.append(snapshot)
        # Trim history
        if len(self._snapshots) > self._max_history:
            self._snapshots = self._snapshots[-self._max_history :]

    def get_history(self, last_n: int = 60) -> list[AnalyticsSnapshot]:
        """Return the last N snapshots."""
        return self._snapshots[-last_n:]

    def reset(self) -> None:
        """Clear all snapshot history."""
        self._snapshots.clear()
        logger.info("Analytics aggregator reset.")

    # TODO: [Part 2] Implement trend calculation (FPS over time)
    # TODO: [Part 2] Implement risk distribution aggregation
    # TODO: [Part 2] Implement CSV/PDF report generation
