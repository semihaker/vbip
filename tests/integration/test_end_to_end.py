"""
Platformun uçtan uca (End-to-End) entegrasyon testleri.

Senaryo:
1. Görüntü (Frame) gelir.
2. Sahte YOLO ve DeepSORT modelleri çalışır.
3. Event Dispatcher (Olay Otobüsü) uyarılır.
4. Rapor oluşturucu bu uyarıyı diske kaydeder.
"""

import os
import time

import numpy as np

from vbip.analytics.reporting.generator import ReportGenerator
from vbip.events.dispatcher import EventDispatcher
from vbip.feature_store.schemas import BoundingBox, CoreEvent
from vbip.pipelines.frame_processing import FrameContainer
from vbip.vision.interfaces import BaseDetector, BaseTracker
from vbip.vision.pipeline import VisionPipelineManager
from vbip.vision.schemas import DetectionResult, TrackResult


class DummyDetector(BaseDetector):
    def load_model(self): pass
    def detect(self, frame):
        return [
            DetectionResult(
                bbox=BoundingBox(x1=0, y1=0, x2=10, y2=10, confidence=0.9),
                class_id=0, class_name="person"
            )
        ]
    def detect_batch(self, frames): return []

class DummyTracker(BaseTracker):
    def update(self, frame, detections):
        return [
            TrackResult(
                track_id="t1", bbox=d.bbox, class_id=d.class_id, 
                class_name=d.class_name, is_active=True
            ) for d in detections
        ]
    def reset(self): pass


def test_end_to_end_flow(tmp_path):
    # 1. Event Dispatcher kurulumu
    dispatcher = EventDispatcher()
    
    received_events = []
    def mock_sub(event: CoreEvent):
        received_events.append(event.model_dump())
        
    dispatcher.subscribe("*", mock_sub)
    dispatcher.start()
    
    # 2. Vision Pipeline kurulumu
    pipeline = VisionPipelineManager(DummyDetector(), DummyTracker())
    pipeline.initialize()
    
    # Sahte görüntü
    frame = FrameContainer(
        frame_id=1, timestamp=time.time(), image=np.zeros((10,10,3)), 
        original_width=10, original_height=10, source_fps=30
    )
    
    # Akışı başlat
    stream = pipeline.process_stream(iter([frame]))
    processed = next(stream)
    
    # 3. Kural motorunu simüle et ve olay yayınla
    tracks = processed.metadata["vision"]["tracks"]
    for t in tracks:
        event = CoreEvent(
            event_id="test.rule.violation",
            track_id=t["track_id"],
            frame_id=processed.frame_id,
            timestamp=processed.timestamp,
            confidence=1.0
        )
        dispatcher.publish(event)
        
    # Asenkron kuyruğun işlemesi için bekle
    time.sleep(0.2)
    dispatcher.stop()
    
    assert len(received_events) == 1
    
    # 4. Rapor oluşturucu (JSON ve HTML)
    report_dir = tmp_path / "reports"
    generator = ReportGenerator(output_dir=str(report_dir))
    
    json_path = generator.generate_json(received_events)
    html_path = generator.generate_html(received_events)
    
    assert json_path.exists()
    assert html_path.exists()
