import argparse
import pickle

import numpy as np
from sklearn.metrics import log_loss

from utils.logging import get_logger

logger = get_logger(__name__)


def main():
    parser = argparse.ArgumentParser(description="Evaluate model (placeholder)")
    parser.add_argument("--model-path", required=True)
    args = parser.parse_args()

    with open(args.model_path, "rb") as f:
        model = pickle.load(f)

    X = np.random.rand(40, model.n_features_)
    y = (X.sum(axis=1) > 2.5).astype(int)
    preds = model.predict_proba(X)[:, 1]
    loss = log_loss(y, preds)
    logger.info("Log loss: %.4f", loss)


if __name__ == "__main__":
    main()
