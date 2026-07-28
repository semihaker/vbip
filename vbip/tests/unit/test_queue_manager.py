"""Unit tests for QueueManager."""

from app.pipelines.queue_manager import QueueManager


def test_queue_manager_put_get():
    qm = QueueManager(maxsize=10)
    assert qm.put("frame", "data_1") is True
    assert qm.put("frame", "data_2") is True

    assert qm.get("frame") == "data_1"
    assert qm.get("frame") == "data_2"
    assert qm.get("frame", timeout=0.1) is None


def test_queue_manager_stats():
    qm = QueueManager(maxsize=10)
    qm.put("detection", "result")
    stats = qm.get_stats("detection")

    assert stats.size == 1
    assert stats.total_put == 1
    assert stats.total_get == 0


def test_queue_manager_invalid_name():
    qm = QueueManager()
    assert qm.put("invalid_queue", "data") is False
    assert qm.get("invalid_queue") is None
