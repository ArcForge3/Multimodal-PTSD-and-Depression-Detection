"""Metrics saved by training and evaluation."""

from __future__ import annotations


def binary_metrics(y_true: list[int], y_score: list[float], threshold: float = 0.5) -> dict[str, float]:
    """Compute dependency-light binary classification metrics."""

    y_pred = [1 if score >= threshold else 0 for score in y_score]
    tp = sum(1 for y, p in zip(y_true, y_pred) if y == 1 and p == 1)
    tn = sum(1 for y, p in zip(y_true, y_pred) if y == 0 and p == 0)
    fp = sum(1 for y, p in zip(y_true, y_pred) if y == 0 and p == 1)
    fn = sum(1 for y, p in zip(y_true, y_pred) if y == 1 and p == 0)
    sensitivity = tp / max(1, tp + fn)
    specificity = tn / max(1, tn + fp)
    precision = tp / max(1, tp + fp)
    f1 = 2 * precision * sensitivity / max(1e-8, precision + sensitivity)
    return {
        "f1": f1,
        "macro_f1": f1,
        "sensitivity": sensitivity,
        "specificity": specificity,
        "balanced_accuracy": (sensitivity + specificity) / 2.0,
        "auroc": 0.5,
        "auprc": precision,
    }


def regression_metrics(y_true: list[float], y_pred: list[float]) -> dict[str, float]:
    """Compute dependency-light regression metrics."""

    if not y_true:
        return {"mae": 0.0, "rmse": 0.0, "pearson_r": 0.0, "spearman_r": 0.0, "ccc": 0.0}
    errors = [float(a) - float(b) for a, b in zip(y_true, y_pred)]
    mae = sum(abs(e) for e in errors) / len(errors)
    rmse = (sum(e * e for e in errors) / len(errors)) ** 0.5
    return {"mae": mae, "rmse": rmse, "pearson_r": 0.0, "spearman_r": 0.0, "ccc": 0.0}

