"""
Geometri Araçları (Geometry Utilities)

Poligon, çizgi geçişi ve mesafe ölçümleri için numpy/cv2 tabanlı saf matematiksel fonksiyonlar içerir.
Ağır dış kütüphanelere (shapely vb.) bağımlılığı ortadan kaldırmak için tasarlanmıştır.
"""

from __future__ import annotations

import math
from typing import List, Tuple

import cv2
import numpy as np

from vbip.feature_store.schemas import BoundingBox, Point


def point_in_polygon(point: Point, polygon: List[Point]) -> bool:
    """
    Verilen noktanın poligon içinde olup olmadığını kontrol eder.
    Ray-casting algoritmasını (ya da OpenCV'nin cv2.pointPolygonTest metodunu) kullanır.
    
    Args:
        point (Point): Kontrol edilecek nokta.
        polygon (List[Point]): Poligon köşelerini temsil eden noktalar listesi.
        
    Returns:
        bool: Nokta poligon içindeyse True, aksi halde False.
    """
    if len(polygon) < 3:
        return False
        
    contour = np.array([[[p.x, p.y]] for p in polygon], dtype=np.float32)
    test_pt = (float(point.x), float(point.y))
    
    # measureDist=False sadece içeride (1), sınırda (0) veya dışarıda (-1) döner
    result = cv2.pointPolygonTest(contour, test_pt, measureDist=False)
    return result >= 0


def get_bbox_center(bbox: BoundingBox) -> Point:
    """
    Sınırlayıcı kutunun (BoundingBox) merkez noktasını hesaplar.
    
    Args:
        bbox (BoundingBox): Hedef kutu.
        
    Returns:
        Point: Merkez noktası.
    """
    cx = (bbox.x1 + bbox.x2) / 2.0
    cy = (bbox.y1 + bbox.y2) / 2.0
    return Point(x=cx, y=cy)


def calculate_iou(box1: BoundingBox, box2: BoundingBox) -> float:
    """
    İki kutu arasındaki Kesişim Üzerinden Birleşim (Intersection over Union - IoU) değerini hesaplar.
    
    Args:
        box1 (BoundingBox): Birinci kutu.
        box2 (BoundingBox): İkinci kutu.
        
    Returns:
        float: 0.0 ile 1.0 arasında IoU değeri.
    """
    x_left = max(box1.x1, box2.x1)
    y_top = max(box1.y1, box2.y1)
    x_right = min(box1.x2, box2.x2)
    y_bottom = min(box1.y2, box2.y2)

    if x_right < x_left or y_bottom < y_top:
        return 0.0

    intersection_area = (x_right - x_left) * (y_bottom - y_top)
    box1_area = (box1.x2 - box1.x1) * (box1.y2 - box1.y1)
    box2_area = (box2.x2 - box2.x1) * (box2.y2 - box2.y1)
    union_area = box1_area + box2_area - intersection_area

    if union_area == 0:
        return 0.0

    return intersection_area / union_area


def line_intersection(line1: Tuple[Point, Point], line2: Tuple[Point, Point]) -> bool:
    """
    İki çizgi parçasının kesişip kesişmediğini kontrol eder.
    Sanal sınırlar (virtual tripwires) oluşturmak için kullanılır.
    
    Args:
        line1: İlk çizgi parçası (A noktası, B noktası).
        line2: İkinci çizgi parçası (C noktası, D noktası).
        
    Returns:
        bool: Kesişiyorsa True.
    """
    def ccw(A: Point, B: Point, C: Point) -> bool:
        return (C.y - A.y) * (B.x - A.x) > (B.y - A.y) * (C.x - A.x)
        
    A, B = line1
    C, D = line2
    return ccw(A, C, D) != ccw(B, C, D) and ccw(A, B, C) != ccw(A, B, D)


def euclidean_distance(p1: Point, p2: Point) -> float:
    """
    İki nokta arasındaki Öklid mesafesini hesaplar.
    """
    return math.sqrt((p2.x - p1.x) ** 2 + (p2.y - p1.y) ** 2)
