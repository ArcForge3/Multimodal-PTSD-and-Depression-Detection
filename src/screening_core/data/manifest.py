"""Manifest loading and validation."""

from __future__ import annotations

import csv
from pathlib import Path

from screening_core.exceptions import ValidationError

MANDATORY_COLUMNS = {"session_id", "participant_id", "split", "questionnaire_json_path"}
DEPRESSION_LABEL_GROUP = {"phq9_total", "phq8_total", "depression_binary"}
PTSD_LABEL_GROUP = {"pcl5_total", "pclc_total", "ptsd_binary"}
MODALITY_COLUMNS = {
    "transcript_json_path",
    "audio_path",
    "video_path",
    "openface_features_path",
    "opensmile_features_path",
}


def load_manifest_csv(path: str | Path) -> list[dict[str, str]]:
    """Load a manifest CSV as dictionaries."""

    with Path(path).open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def validate_manifest_rows(rows: list[dict[str, str]]) -> None:
    """Fail fast when mandatory columns, labels, or modalities are missing."""

    if not rows:
        raise ValidationError("manifest is empty")
    columns = set(rows[0].keys())
    missing = sorted(MANDATORY_COLUMNS - columns)
    if missing:
        raise ValidationError(f"manifest missing mandatory columns: {missing}")
    if not (columns & DEPRESSION_LABEL_GROUP):
        raise ValidationError("manifest needs PHQ/depression label column")
    if not (columns & PTSD_LABEL_GROUP):
        raise ValidationError("manifest needs PCL/PTSD label column")
    if not (columns & MODALITY_COLUMNS):
        raise ValidationError("manifest needs at least one media/transcript/feature column")
    for row in rows:
        has_dep = any(_present(row.get(col)) for col in DEPRESSION_LABEL_GROUP)
        has_ptsd = any(_present(row.get(col)) for col in PTSD_LABEL_GROUP)
        has_modality = any(_present(row.get(col)) for col in MODALITY_COLUMNS)
        if not has_dep or not has_ptsd or not has_modality:
            raise ValidationError(f"manifest row {row.get('session_id')} missing label or modality")


def build_demo_manifest() -> list[dict[str, str]]:
    """Return a tiny in-memory manifest for smoke tests."""

    return [
        {
            "session_id": "demo-session-001",
            "participant_id": "p001",
            "split": "train",
            "questionnaire_json_path": "tests/fixtures/demo_questionnaire.json",
            "transcript_json_path": "tests/fixtures/demo_transcript.json",
            "phq9_total": "5",
            "pcl5_total": "16",
            "depression_binary": "0",
            "ptsd_binary": "0",
        },
        {
            "session_id": "demo-session-002",
            "participant_id": "p002",
            "split": "val",
            "questionnaire_json_path": "tests/fixtures/demo_questionnaire.json",
            "transcript_json_path": "tests/fixtures/demo_transcript.json",
            "phq9_total": "10",
            "pcl5_total": "35",
            "depression_binary": "1",
            "ptsd_binary": "1",
        },
    ]


def _present(value: str | None) -> bool:
    """Return true when a manifest cell contains a useful value."""

    return value is not None and str(value).strip() not in {"", "nan", "None"}

