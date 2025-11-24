from typing import List, Optional

import numpy as np


def rolling_mean(values: List[float], window: int) -> Optional[float]:
    if not values or window <= 0:
        return None
    arr = np.array(values[-window:], dtype=float)
    return float(np.nanmean(arr))


def volatility(values: List[float]) -> Optional[float]:
    if not values:
        return None
    arr = np.array(values, dtype=float)
    return float(np.nanstd(arr))
