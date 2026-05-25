"""Pooling helpers."""


def mean_pool(values: list[list[float]]) -> list[float]:
    """Mean-pool a sequence of vectors."""

    if not values:
        return []
    width = len(values[0])
    return [sum(row[idx] for row in values) / len(values) for idx in range(width)]

