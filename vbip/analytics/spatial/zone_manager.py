"""
İlgi Alanları Yöneticisi (Zone Manager).

Kameralardaki poligon bölgeleri (Zone) yönetir ve giriş, çıkış veya 
bölge ihlali (loitering) gibi durumları tespit eder.
"""

from __future__ import annotations

import time
from typing import Dict

from loguru import logger

from vbip.analytics.spatial.geometry import get_bbox_center, point_in_polygon
from vbip.feature_store.schemas import TrackState, Zone


class ZoneManager:
    """
    Kamera görünümündeki özel bölgeleri (Zone) yöneten sınıf.
    İzlenen nesnelerin (Track) hangi bölgelerde bulunduğunu takip eder.
    """

    def __init__(self) -> None:
        self.zones: Dict[str, Zone] = {}
        # Hangi track'in (ID) hangi zone (ID) içinde olduğunu ve giriş zamanını tutar
        # Format: { track_id: { zone_id: entry_timestamp } }
        self.active_occupancies: Dict[str, Dict[str, float]] = {}

    def add_zone(self, zone: Zone) -> None:
        """Yeni bir bölge kaydeder."""
        self.zones[zone.zone_id] = zone
        logger.debug(f"Bölge eklendi: {zone.name} ({zone.zone_id})")

    def remove_zone(self, zone_id: str) -> None:
        """Bölgeyi siler."""
        if zone_id in self.zones:
            del self.zones[zone_id]
            logger.debug(f"Bölge silindi: {zone_id}")

    def update_track_states(self, tracks: list[TrackState]) -> list[dict]:
        """
        Gelen iz bilgilerine göre nesnelerin bölge durumlarını günceller
        ve tespit edilen olayları döndürür.
        
        Args:
            tracks: Mevcut frame'deki aktif izler.
            
        Returns:
            list[dict]: Oluşan olaylar listesi (ör. entry, exit, loitering).
        """
        current_time = time.time()
        events = []
        
        # Mevcut frame'deki tüm track ID'ler
        active_track_ids = {track.track_id for track in tracks}

        for track in tracks:
            center = get_bbox_center(track.bbox)
            track_id = track.track_id
            
            if track_id not in self.active_occupancies:
                self.active_occupancies[track_id] = {}

            for zone_id, zone in self.zones.items():
                is_inside = point_in_polygon(center, zone.polygon)
                was_inside = zone_id in self.active_occupancies[track_id]

                if is_inside and not was_inside:
                    # Bölgeye giriş
                    self.active_occupancies[track_id][zone_id] = current_time
                    events.append({
                        "type": "zone_entry",
                        "track_id": track_id,
                        "zone_id": zone_id,
                        "timestamp": current_time
                    })
                
                elif not is_inside and was_inside:
                    # Bölgeden çıkış
                    dwell_time = current_time - self.active_occupancies[track_id][zone_id]
                    del self.active_occupancies[track_id][zone_id]
                    events.append({
                        "type": "zone_exit",
                        "track_id": track_id,
                        "zone_id": zone_id,
                        "dwell_time": dwell_time,
                        "timestamp": current_time
                    })
                
                elif is_inside and was_inside:
                    # Halen içeride (Loitering / Dwell kontrolü)
                    dwell_time = current_time - self.active_occupancies[track_id][zone_id]
                    # Örnek: Metadata'da max_dwell tanımlanmışsa ihlali tetikle
                    max_dwell = zone.metadata.get("max_dwell_seconds")
                    if max_dwell and dwell_time > max_dwell:
                        # Tekrarlamayı önlemek için threshold kontrolü yapılabilir
                        events.append({
                            "type": "loitering",
                            "track_id": track_id,
                            "zone_id": zone_id,
                            "dwell_time": dwell_time,
                            "timestamp": current_time
                        })

        # Silinmiş veya kaybolmuş track'lerin çıkışını otomatik ver
        lost_tracks = set(self.active_occupancies.keys()) - active_track_ids
        for t_id in lost_tracks:
            for z_id, entry_time in self.active_occupancies[t_id].items():
                events.append({
                    "type": "zone_exit",
                    "track_id": t_id,
                    "zone_id": z_id,
                    "dwell_time": current_time - entry_time,
                    "timestamp": current_time,
                    "note": "track_lost"
                })
            del self.active_occupancies[t_id]

        return events
