import argparse

from features.fatigue import fatigue_record
from utils.logging import get_logger

logger = get_logger(__name__)


def main():
    parser = argparse.ArgumentParser(description="Compute match features (stub)")
    parser.add_argument("--rest-days", type=int, default=3)
    parser.add_argument("--travel-km", type=float, default=0.0)
    args = parser.parse_args()

    fatigue = fatigue_record(args.rest_days, args.travel_km, match_load_index=1.0, back_to_back_weeks=0, surface_change_penalty=0)
    logger.info("Sample fatigue index: %s", fatigue)


if __name__ == "__main__":
    main()
