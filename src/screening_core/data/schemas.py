"""Data schemas for raw and processed sessions."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ManifestRecord:
    """One row from the training manifest."""

    session_id: str
    participant_id: str
    split: str
    questionnaire_json_path: str
    transcript_json_path: str | None = None
    audio_path: str | None = None
    video_path: str | None = None
    openface_features_path: str | None = None
    opensmile_features_path: str | None = None
    labels: dict[str, str | float | int | None] = field(default_factory=dict)

