from typing import List, Dict

from utils.geocode import geocode_city
from utils.logging import get_logger

logger = get_logger(__name__)


def enrich_tournaments(raw_tournaments: List[Dict]) -> List[Dict]:
    """Attach coordinates via geocoding."""
    enriched = []
    for t in raw_tournaments:
        coords = geocode_city(t["city"], t["country"])
        enriched.append({**t, "lat": coords[0] if coords else None, "lon": coords[1] if coords else None})
    logger.info("Enriched %s tournaments", len(enriched))
    return enriched
