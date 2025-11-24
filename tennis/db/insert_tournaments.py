from typing import List, Dict

from scrapers.tournaments import enrich_tournaments
from utils.db import get_engine, insert_rows
from utils.logging import get_logger

logger = get_logger(__name__)


def load_seed_tournaments() -> List[Dict]:
    """Seed with manual tournaments until scraping is added."""
    return [
        {"name": "WTA 125 Limoges", "level": "WTA125", "city": "Limoges", "country": "France", "surface": "indoor", "start_date": "2024-12-10", "end_date": "2024-12-17"},
    ]


def main():
    engine = get_engine()
    tournaments = enrich_tournaments(load_seed_tournaments())
    insert_rows(engine, "tournaments", tournaments)
    logger.info("Inserted %s tournaments", len(tournaments))


if __name__ == "__main__":
    main()
