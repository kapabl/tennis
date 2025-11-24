import argparse

import numpy as np
from sklearn.ensemble import GradientBoostingClassifier

from utils.logging import get_logger

logger = get_logger(__name__)


def train_dummy():
    """Placeholder training with synthetic data."""
    X = np.random.rand(100, 5)
    y = (X.sum(axis=1) > 2.5).astype(int)
    model = GradientBoostingClassifier()
    model.fit(X, y)
    return model


def main():
    parser = argparse.ArgumentParser(description="Train model (placeholder)")
    parser.add_argument("--save-path", default="models/model.pkl")
    args = parser.parse_args()

    model = train_dummy()
    logger.info("Trained dummy model")
    with open(args.save_path, "wb") as f:
        import pickle

        pickle.dump(model, f)
    logger.info("Saved model to %s", args.save_path)


if __name__ == "__main__":
    main()
