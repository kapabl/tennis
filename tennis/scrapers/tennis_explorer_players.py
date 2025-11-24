from typing import List, Dict, Optional

import requests
from bs4 import BeautifulSoup

from utils.logging import get_logger

logger = get_logger(__name__)
BASE_URL = "https://www.tennisexplorer.com/ranking/wta-women/"


def _clean_name(text: str) -> str:
    return " ".join(text.split())


def _slugify(name: str) -> str:
    return name.lower().replace(" ", "-")


def fetch_players(pages: int = 1) -> List[Dict]:
    """
    Fetch WTA players from TennisExplorer rankings.
    :param pages: number of ranking pages to crawl (20 players per page).
    """
    players: List[Dict] = []
    for page in range(1, pages + 1):
        url = BASE_URL if page == 1 else f"{BASE_URL}?page={page}"
        resp = requests.get(url, timeout=20)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        rows = soup.select("table.ranking-table tr")
        for row in rows:
            rank_cell = row.find("td", {"class": "rank"})
            name_cell = row.find("td", {"class": "name"})
            country_cell = row.find("td", {"class": "country"})
            if not (rank_cell and name_cell and country_cell):
                continue
            name = _clean_name(name_cell.get_text(strip=True))
            country = country_cell.get_text(strip=True)
            players.append(
                {
                    "slug": _slugify(name),
                    "name": name,
                    "country": country,
                }
            )
        logger.info("Fetched %s players from page %s", len(players), page)
    return players


if __name__ == "__main__":
    fetch_players(pages=3)
