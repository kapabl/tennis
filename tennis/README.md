# Tennis Betting Engine

WIP repository to build a tennis betting pipeline: scrape data, store it in Postgres, engineer fatigue and form features, and train models for expected value (EV) betting.

## Layout

- `db/` – schema and loaders.
- `scrapers/` – sources for players, tournaments, matches, odds.
- `features/` – fatigue, travel, rest-days, and serve/return metrics.
- `models/` – training, evaluation, and prediction entrypoints.
- `cli/` – orchestrated commands to update data, compute features, and EV.
- `utils/` – shared helpers (logging, haversine, geocoding).
- `data/` – local cache for raw/processed artifacts.

## Quickstart

1) Install deps: `python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`.
2) Create a Postgres DB and apply `db/schema.sql` (see `docs/setup.md` for Docker-based steps).
3) Copy env template and set creds: `cp .env.example .env` (defaults to `tennis_user/tennis_user_123`; edit if different).
4) Run CLI stubs to verify wiring: `python cli/update_data.py --dry-run`.

## Next steps

- Flesh out scrapers for TennisExplorer/OddsPortal.
- Implement ingestion scripts to persist scraped data.
- Expand feature engineering (rolling stats, volatility, EV calculator).
- Add tests and CI.
