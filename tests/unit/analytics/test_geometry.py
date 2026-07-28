"""Geometri fonksiyonları testleri."""

from vbip.analytics.spatial.geometry import (
    Point, BoundingBox, point_in_polygon, get_bbox_center, calculate_iou, line_intersection
)

def test_point_in_polygon():
    # Basit kare
    polygon = [Point(x=0, y=0), Point(x=10, y=0), Point(x=10, y=10), Point(x=0, y=10)]
    
    # İçeride
    assert point_in_polygon(Point(x=5, y=5), polygon) is True
    # Dışarıda
    assert point_in_polygon(Point(x=15, y=5), polygon) is False

def test_get_bbox_center():
    bbox = BoundingBox(x1=0, y1=0, x2=10, y2=10, confidence=1.0)
    center = get_bbox_center(bbox)
    assert center.x == 5.0
    assert center.y == 5.0

def test_calculate_iou():
    box1 = BoundingBox(x1=0, y1=0, x2=10, y2=10, confidence=1.0)
    box2 = BoundingBox(x1=5, y1=5, x2=15, y2=15, confidence=1.0)
    
    iou = calculate_iou(box1, box2)
    # Kesişim: 5x5 = 25
    # Birleşim: 100 + 100 - 25 = 175
    # IoU: 25 / 175 = 0.1428...
    assert round(iou, 4) == 0.1429

def test_line_intersection():
    # Çapraz kesişen çizgiler
    l1 = (Point(x=0, y=0), Point(x=10, y=10))
    l2 = (Point(x=0, y=10), Point(x=10, y=0))
    assert line_intersection(l1, l2) is True
    
    # Kesişmeyen paralel çizgiler
    l3 = (Point(x=0, y=0), Point(x=10, y=0))
    l4 = (Point(x=0, y=5), Point(x=10, y=5))
    assert line_intersection(l3, l4) is False
