"""Loss helpers for multitask training."""


def masked_mean_loss(predictions: list[float], targets: list[float | None]) -> float:
    """Compute mean absolute error while ignoring missing labels."""

    pairs = [(p, t) for p, t in zip(predictions, targets) if t is not None]
    if not pairs:
        return 0.0
    return sum(abs(float(p) - float(t)) for p, t in pairs) / len(pairs)

