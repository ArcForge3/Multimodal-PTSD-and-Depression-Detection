"""Export final inference bundle."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from screening_core.utils.io import write_json, write_text
from screening_core.version import MODEL_VERSION


def export_bundle(output_dir: str = "outputs/exported_bundle") -> dict:
    """Write a minimal exported inference bundle."""

    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    manifest = {
        "model_version": MODEL_VERSION,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "artifacts": {
            "fusion_model": "fusion_model.pt",
            "calibration": "calibration.json",
            "report_schema": "report_schema.json",
        },
    }
    write_json(out / "bundle_manifest.json", manifest)
    write_text(out / "model_version.txt", MODEL_VERSION + "\n")
    write_text(out / "preprocessing_config.yaml", "mock_mode: true\n")
    write_json(out / "fusion_model.pt", {"type": "late_fusion_mock"})
    write_json(out / "calibration.json", {"temperature": 1.0})
    write_json(out / "label_schema.json", {"conditions": ["depression", "ptsd"]})
    write_json(out / "report_schema.json", {"type": "object"})
    write_text(out / "model_card.md", "# Model Card\n\nMock exported bundle.\n")
    return manifest

