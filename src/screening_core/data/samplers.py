"""Sampler placeholders for imbalanced and distributed training."""


def class_balanced_weights(labels: list[int]) -> list[float]:
    """Return inverse-frequency weights for binary labels."""

    counts = {label: labels.count(label) for label in set(labels)}
    return [1.0 / max(1, counts[label]) for label in labels]

