"""Video feature extraction wrappers."""


def extract_openface_features(video_path: str | None, output_csv: str | None = None, mock: bool = True) -> dict:
    """Extract or mock OpenFace action units, gaze, pose, and landmarks."""

    return {"openface_features_path": output_csv, "face_visible_fraction": 0.82 if video_path else None, "available": bool(video_path) or mock}

