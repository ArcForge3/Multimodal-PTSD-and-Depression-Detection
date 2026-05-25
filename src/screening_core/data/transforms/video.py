"""Video transforms."""


def mock_video_embedding(path: str | None) -> list[float]:
    """Return a deterministic tiny video embedding for smoke tests."""

    return [float(len(path or "")) % 5 / 5.0]

