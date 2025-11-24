from datetime import date, timedelta
from typing import List, Dict, Optional

import requests
from bs4 import BeautifulSoup

from utils.logging import get_logger

logger = get_logger(__name__)
BASE_URL = "https://www.tennisexplorer.com/results/"


def fetch_matches_for_date(day: date) -> List[Dict]:
    """
    Scrape WTA match results for a given date from TennisExplorer.
    Returns a list of dicts with player names, opponents, tournament label, round, score, and result.
    """
    params = {"type": "wta", "year": day.year, "month": day.month, "day": day.day}
    resp = requests.get(BASE_URL, params=params, timeout=20)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    matches: List[Dict] = []
    current_tournament: Optional[str] = None

    # TennisExplorer structures results in blocks per tournament within the day.
    for container in soup.select("div#center div.box"):
        header = container.find("h3")
        if header:
            current_tournament = header.get_text(strip=True)
        for row in container.select("tr"):
            name_cells = row.select("td.t-name a")
            score_cell = row.select_one("td.t-score")
            round_cell = row.select_one("td.tl")

            if len(name_cells) < 2:
                continue

            player = name_cells[0].get_text(strip=True)
            opponent = name_cells[1].get_text(strip=True)
            score = score_cell.get_text(" ", strip=True) if score_cell else None
            rnd = round_cell.get_text(strip=True) if round_cell else None
            result = _derive_result(score)

            matches.append(
                {
                    "match_date": day.isoformat(),
                    "tournament": current_tournament,
                    "round": rnd,
                    "player": player,
                    "opponent": opponent,
                    "score": score,
                    "result": result,
                }
            )

    logger.info("Fetched %s matches for %s", len(matches), day)
    return matches


def fetch_matches_rolling(days_back: int = 3) -> List[Dict]:
    """Fetch matches for the last `days_back` days (inclusive of today)."""
    out: List[Dict] = []
    today = date.today()
    for delta in range(days_back):
        day = today - timedelta(days=delta)
        out.extend(fetch_matches_for_date(day))
    return out


def _derive_result(score: Optional[str]) -> Optional[str]:
    if not score:
        return None
    # TennisExplorer lists winner first; consider score presence as a win for the first player.
    return "W"


if __name__ == "__main__":
    fetch_matches_for_date(date.today())
