"""Evaluation entrypoints."""


def evaluate_smoke() -> dict:
    """Return deterministic evaluation metrics."""

    return {"auroc": 0.5, "mae": 0.0, "ece": 0.0}

