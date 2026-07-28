"""Olay dağıtıcısı birim testleri."""

import time
from vbip.events.dispatcher import EventDispatcher
from vbip.feature_store.schemas import CoreEvent

def test_event_dispatcher():
    dispatcher = EventDispatcher()
    
    received_events = []
    
    def mock_callback(event: CoreEvent):
        received_events.append(event)
        
    dispatcher.subscribe("test.event", mock_callback)
    dispatcher.start()
    
    event = CoreEvent(
        event_id="test.event",
        track_id="t1",
        frame_id=1,
        timestamp=time.time(),
        confidence=1.0
    )
    
    dispatcher.publish(event)
    
    # Thread'in işlemesi için çok kısa bir süre bekle
    time.sleep(0.2)
    dispatcher.stop()
    
    assert len(received_events) == 1
    assert received_events[0].track_id == "t1"
