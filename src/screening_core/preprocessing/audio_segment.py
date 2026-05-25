"""Audio segmentation and VAD placeholders."""


def participant_windows(audio_path: str | None, mock: bool = True) -> list[tuple[float, float]]:
    """Return participant speech windows."""

    if not audio_path:
        return []
    return [(0.0, 10.0)] if mock else []

