from dataclasses import dataclass
from typing import Optional


@dataclass
class FatigueInputs:
    rest_days: int
    travel_distance_km: float
    match_load_index: float
    back_to_back_weeks: int
    surface_change_penalty: float


def compute_fatigue_index(inputs: FatigueInputs) -> float:
    """Composite fatigue score; tune weights as you gather data."""
    rest_penalty = max(0, 5 - inputs.rest_days) * 1.2
    travel_penalty = min(inputs.travel_distance_km / 500, 4.0)
    load_penalty = inputs.match_load_index * 0.8
    b2b_penalty = inputs.back_to_back_weeks * 1.5
    surface_penalty = inputs.surface_change_penalty
    score = rest_penalty + travel_penalty + load_penalty + b2b_penalty + surface_penalty
    return round(score, 3)


def fatigue_record(
    rest_days: Optional[int],
    travel_distance_km: Optional[float],
    match_load_index: Optional[float],
    back_to_back_weeks: Optional[int],
    surface_change_penalty: Optional[float],
) -> float:
    """Safe wrapper handling missing inputs."""
    inputs = FatigueInputs(
        rest_days=rest_days or 0,
        travel_distance_km=travel_distance_km or 0.0,
        match_load_index=match_load_index or 0.0,
        back_to_back_weeks=back_to_back_weeks or 0,
        surface_change_penalty=surface_change_penalty or 0.0,
    )
    return compute_fatigue_index(inputs)
