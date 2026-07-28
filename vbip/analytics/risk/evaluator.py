"""
Risk Skoru Değerlendirici.

Gerçek zamanlı olay ağırlıklarını ve zamansal azalma (temporal decay) 
faktörünü hesaplayarak toplam risk skorunu bulur.
"""

from __future__ import annotations

import math
from typing import Dict, List

from loguru import logger

from vbip.feature_store.schemas import CoreEvent
from vbip.platform.event_registry import EventRegistry


class RiskEvaluator:
    """
    EventRegistry üzerindeki olay tanımlarından risk ağırlıklarını alarak,
    belirli bir hedef (track) için toplam güncel risk skorunu hesaplar.
    """

    def __init__(self, event_registry: EventRegistry, half_life_seconds: float = 60.0) -> None:
        """
        Args:
            event_registry: Olay tanımlarını ve ağırlıklarını barındıran merkezi kayıt.
            half_life_seconds: Bir olayın risk etkisinin yarılanma ömrü (saniye cinsinden).
        """
        self.registry = event_registry
        self.half_life_seconds = half_life_seconds
        
        # ln(2) / half_life denklemiyle decay constant (lambda) hesaplanıyor
        self.decay_constant = math.log(2) / self.half_life_seconds
        logger.debug(f"RiskEvaluator başlatıldı. Yarılanma ömrü: {half_life_seconds}s")

    def calculate_current_risk(self, events: List[CoreEvent], current_time: float) -> float:
        """
        Geçmiş olay listesine dayanarak hedefin güncel risk skorunu hesaplar.
        Her olayın taban ağırlığı, zaman ilerledikçe üssel (exponential) olarak azalır.
        
        Formül: Current_Weight = Base_Weight * e^(-lambda * delta_t)
        
        Args:
            events: Hedefe ait geçmiş olaylar listesi.
            current_time: Güncel zaman damgası (saniye).
            
        Returns:
            0.0 ile 1.0 arasında normalize edilmiş (opsiyonel) veya 
            açık uçlu toplam risk skoru. (Burada 1.0 maksimum olacak şekilde sınırlandırıldı).
        """
        total_risk = 0.0
        
        for event in events:
            # Olay tanımını registry'den çek
            definition = self.registry.get(event.event_id)
            if not definition:
                logger.warning(f"Kayıtsız event_id ile karşılaşıldı: {event.event_id}")
                continue
                
            base_weight = definition.base_risk_weight
            
            # Zaman farkı (delta t)
            delta_t = current_time - event.timestamp
            
            # Eğer olay gelecekte görünüyorsa (senkronizasyon hatası), delta_t'yi sıfırla
            if delta_t < 0:
                delta_t = 0.0
                
            # Üssel azalma hesapla
            decayed_weight = base_weight * math.exp(-self.decay_constant * delta_t)
            
            total_risk += decayed_weight
            
        # Toplam riski 0.0 ile 1.0 arasına kırp
        return min(max(total_risk, 0.0), 1.0)
