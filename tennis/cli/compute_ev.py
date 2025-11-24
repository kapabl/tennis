import argparse

from utils.logging import get_logger

logger = get_logger(__name__)


def expected_value(price: float, model_prob: float) -> float:
    implied = 1 / price if price else 0
    return round(model_prob * price - 1, 4)


def main():
    parser = argparse.ArgumentParser(description="Compute EV for a single price/prob pair.")
    parser.add_argument("--price", type=float, required=True)
    parser.add_argument("--prob", type=float, required=True, help="Model win probability (0-1)")
    args = parser.parse_args()

    ev = expected_value(args.price, args.prob)
    logger.info("EV at price %.3f and prob %.3f = %.4f", args.price, args.prob, ev)


if __name__ == "__main__":
    main()
