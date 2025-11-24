from scrapers.tennis_explorer_players import fetch_players
from utils.db import get_engine, insert_rows
from utils.logging import get_logger

logger = get_logger(__name__)


def main():
    engine = get_engine()
    players = fetch_players()
    if not players:
        logger.warning("No players fetched")
        return
    insert_rows(engine, "players", players)
    logger.info("Inserted %s players", len(players))


if __name__ == "__main__":
    main()
