import argparse
import pickle

import numpy as np

from utils.logging import get_logger

logger = get_logger(__name__)


def main():
    parser = argparse.ArgumentParser(description="Predict win probabilities (placeholder)")
    parser.add_argument("--model-path", required=True)
    parser.add_argument("--rows", type=int, default=5)
    args = parser.parse_args()

    with open(args.model_path, "rb") as f:
        model = pickle.load(f)

    X = np.random.rand(args.rows, model.n_features_)
    probs = model.predict_proba(X)[:, 1]
    for i, p in enumerate(probs):
        logger.info("Row %s prob: %.3f", i, p)


if __name__ == "__main__":
    main()
