"""Risk motoru testleri."""

import time
from vbip.analytics.risk.evaluator import RiskEvaluator
from vbip.platform.event_registry import EventRegistry
from vbip.platform.metadata import EventDefinition, EventCategory, EventPriority
from vbip.feature_store.schemas import CoreEvent

def test_risk_evaluator_decay():
    registry = EventRegistry()
    registry.register(
        EventDefinition(
            event_id="test.anomaly",
            name="Anomaly",
            category=EventCategory.ANOMALY,
            priority=EventPriority.HIGH,
            base_risk_weight=0.8,
            plugin_source="test"
        )
    )
    
    # Yarılanma ömrü 60 saniye
    evaluator = RiskEvaluator(registry, half_life_seconds=60.0)
    
    current_time = time.time()
    
    events = [
        CoreEvent(
            event_id="test.anomaly",
            track_id="t1",
            frame_id=1,
            timestamp=current_time - 60.0, # 60 saniye önce (1 yarılanma ömrü)
            confidence=1.0
        )
    ]
    
    risk_score = evaluator.calculate_current_risk(events, current_time)
    
    # Beklenen skor: 0.8 / 2 = 0.4
    assert round(risk_score, 2) == 0.40
