"""
Davranışsal Kural Değerlendirici (Rule Evaluator).

Özelleştirilmiş kural fonksiyonlarını (Callable) çalıştırarak 
Feature Store'dan alınan durumları analiz eder.
"""

from __future__ import annotations

from typing import Any, Callable, Dict, List

from loguru import logger

from vbip.feature_store.schemas import CoreEvent


class RuleEvaluator:
    """
    Belirli kuralları iskelet/keypoint durumları ve hız vektörleri 
    üzerinde çalıştıran motor.
    
    Kurallar Callable (fonksiyon) olarak tanımlanır. Bu, karmaşık bir 
    DSL (Domain Specific Language) yazmaktan daha esnektir ve 
    performanslıdır.
    """

    def __init__(self) -> None:
        # kural_id -> (kural_fonksiyonu, event_id)
        self.rules: Dict[str, Tuple[Callable[[Dict[str, Any]], bool], str]] = {}
        logger.debug("RuleEvaluator başlatıldı.")

    def add_rule(self, rule_id: str, condition_func: Callable[[Dict[str, Any]], bool], event_id: str) -> None:
        """
        Motora yeni bir değerlendirme kuralı ekler.
        
        Args:
            rule_id: Kuralın benzersiz tanımleyicisi.
            condition_func: Parametre olarak iz (track) özelliklerini alan ve boolean dönen fonksiyon.
            event_id: Kural True dönerse tetiklenecek olayın (EventRegistry'deki) ID'si.
        """
        self.rules[rule_id] = (condition_func, event_id)
        logger.debug(f"Kural eklendi: {rule_id} -> Tetikleyeceği olay: {event_id}")

    def evaluate(self, track_id: str, current_features: Dict[str, Any], frame_id: int, timestamp: float) -> List[CoreEvent]:
        """
        Belirtilen izin (track) güncel özelliklerini (features) kurallara karşı çalıştırır.
        
        Args:
            track_id: Değerlendirilen izin ID'si.
            current_features: Feature Store'dan alınan güncel özellikler (sözlük).
            frame_id: Olayın gerçekleştiği kare numarası.
            timestamp: Olay zaman damgası.
            
        Returns:
            Tetiklenen CoreEvent nesnelerinin listesi.
        """
        triggered_events = []
        
        for rule_id, (func, event_id) in self.rules.items():
            try:
                # Kural fonksiyonunu çalıştır
                is_triggered = func(current_features)
                if is_triggered:
                    event = CoreEvent(
                        event_id=event_id,
                        track_id=track_id,
                        frame_id=frame_id,
                        timestamp=timestamp,
                        confidence=1.0 # Kural tabanlı olduğu için kesin kabul edilir
                    )
                    triggered_events.append(event)
            except Exception as e:
                logger.error(f"'{rule_id}' kuralı çalıştırılırken hata: {e}")
                
        return triggered_events
