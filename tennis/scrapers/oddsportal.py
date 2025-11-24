from typing import List, Dict

import requests
from bs4 import BeautifulSoup

from utils.logging import get_logger

logger = get_logger(__name__)


def fetch_odds(url: str) -> List[Dict]:
    """Scrape a single OddsPortal page; expand selector logic per market."""
    resp = requests.get(url, timeout=15)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    rows = soup.select("tr")
    odds = []
    for row in rows:
        cols = [c.get_text(strip=True) for c in row.find_all("td")]
        if len(cols) < 4:
            continue
        match_label = cols[1]
        opening = _safe_float(cols[2])
        closing = _safe_float(cols[3])
        odds.append({"match": match_label, "opening_price": opening, "closing_price": closing})
    logger.info("Fetched %s odds rows from %s", len(odds), url)
    return odds


def _safe_float(val: str):
    try:
        return float(val)
    except Exception:
        return None
