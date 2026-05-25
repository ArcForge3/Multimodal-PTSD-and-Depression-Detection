"""Audio feature extraction wrappers."""


def extract_opensmile_features(audio_path: str | None, output_csv: str | None = None, mock: bool = True) -> dict:
    """Extract or mock eGeMAPS/openSMILE features."""

    return {"opensmile_features_path": output_csv, "egemaps_mean": 0.0, "available": bool(audio_path) or mock}

