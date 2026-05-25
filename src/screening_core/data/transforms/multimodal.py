"""Multimodal transform helpers."""


def modality_mask(record: dict) -> dict[str, bool]:
    """Return modality availability flags."""

    return {
        "text": bool(record.get("transcript_json_path") or record.get("transcript")),
        "audio": bool(record.get("audio_path") or record.get("opensmile_features_path")),
        "video": bool(record.get("video_path") or record.get("openface_features_path")),
    }

