from datetime import date
from typing import List, Optional


def compute_rest_days(prior_match_dates: List[date], current_date: date) -> Optional[int]:
    """Return days since last match; expects prior dates sorted ascending."""
    if not prior_match_dates:
        return None
    last_date = prior_match_dates[-1]
    delta = current_date - last_date
    return delta.days
