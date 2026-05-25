"""Quality-control feature helpers."""


def summarize_qc(transcript_turns: list[dict] | None = None, audio_path: str | None = None, video_path: str | None = None) -> dict:
    """Return deterministic QC summaries for mocked preprocessing."""

    missing = []
    if not transcript_turns:
        missing.append("text")
    if not audio_path:
        missing.append("audio")
    if not video_path:
        missing.append("video")
    return {
        "audio_snr_db": 22.0 if audio_path else None,
        "asr_confidence": 0.91 if transcript_turns else None,
        "face_visible_fraction": 0.82 if video_path else None,
        "missing_modalities": missing,
        "quality_warnings": [f"missing_{name}" for name in missing],
    }

