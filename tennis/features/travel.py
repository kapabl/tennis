from typing import Optional, Tuple

from utils.haversine import haversine_km


def compute_travel_distance(
    prior_coords: Optional[Tuple[float, float]], current_coords: Optional[Tuple[float, float]]
) -> Optional[float]:
    if not prior_coords or not current_coords:
        return None
    return round(haversine_km(prior_coords, current_coords), 3)
