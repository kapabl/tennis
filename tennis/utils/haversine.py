import math
from typing import Tuple


def haversine_km(coord_a: Tuple[float, float], coord_b: Tuple[float, float]) -> float:
    """Great-circle distance in kilometers between two (lat, lon) pairs."""
    lat1, lon1 = coord_a
    lat2, lon2 = coord_b
    radius_km = 6371.0

    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)

    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return radius_km * c
