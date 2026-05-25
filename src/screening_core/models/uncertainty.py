"""Uncertainty helpers."""


def branch_uncertainty(available: bool, quality: float | None = None) -> float:
    """Return a simple uncertainty estimate from availability and quality."""

    if not available:
        return 1.0
    return max(0.05, 0.25 - 0.1 * float(quality or 0.0))

