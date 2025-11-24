from scrapers.tennis_explorer_matches import fetch_matches
from utils.db import get_engine, insert_rows
from utils.logging import get_logger

logger = get_logger(__name__)


def main():
    engine = get_engine()
    raw_matches = fetch_matches()
    if not raw_matches:
        logger.warning("No matches fetched")
        return
    # Placeholder: map raw fields to DB schema once scraping is richer.
    matches = []
    for row in raw_matches:
        matches.append(
            {
                "player_id": None,
                "opponent_id": None,
                "tournament_id": None,
                "match_date": None,
                "round": None,
                "result": row.get("result"),
                "score": None,
                "sets": None,
                "games_won": None,
                "games_lost": None,
                "retired_flag": False,
                "match_length_min": None,
            }
        )
    insert_rows(engine, "matches", matches)
    logger.info("Inserted %s matches", len(matches))


if __name__ == "__main__":
    main()
