"""Audio transforms."""


def mock_audio_embedding(path: str | None) -> list[float]:
    """Return a deterministic tiny audio embedding for smoke tests."""

    return [float(len(path or "")) % 7 / 7.0]

