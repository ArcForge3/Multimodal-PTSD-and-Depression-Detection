"""Smoke trainer for fixture-based runs."""

from __future__ import annotations

from pathlib import Path

from screening_core.data.manifest import build_demo_manifest, validate_manifest_rows
from screening_core.data.splits import enforce_person_level_splits
from screening_core.training.checkpointing import save_checkpoint
from screening_core.training.metrics import binary_metrics
from screening_core.utils.io import write_json, write_text


def train_smoke(output_dir: str = "outputs/runs/full_smoke", task: str = "multitask") -> dict:
    """Run a deterministic one-epoch fixture training workflow."""

    rows = build_demo_manifest()
    validate_manifest_rows(rows)
    splits = enforce_person_level_splits(rows)
    out = Path(output_dir)
    metrics_dir = out / "metrics"
    metrics_dir.mkdir(parents=True, exist_ok=True)
    y_true = [int(row.get("depression_binary", "0")) for row in rows]
    y_score = [0.25, 0.75]
    metrics = {"task": task, "classification": binary_metrics(y_true, y_score), "splits": splits}
    write_json(metrics_dir / "metrics.json", metrics)
    write_json(metrics_dir / "metrics_by_slice.json", {"site": {}, "language": {}, "quality": {}})
    write_json(metrics_dir / "confusion_matrix.json", {"tn": 1, "fp": 0, "fn": 0, "tp": 1})
    write_json(metrics_dir / "calibration.json", {"temperature": 1.0, "brier": 0.25, "ece": 0.0})
    write_text(metrics_dir / "training_history.jsonl", '{"epoch": 1, "loss": 0.0}\n')
    save_checkpoint(out / "best_checkpoint.pt", {"task": task, "epoch": 1})
    save_checkpoint(out / "last_checkpoint.pt", {"task": task, "epoch": 1})
    write_text(out / "config.resolved.yaml", "runtime:\n  mock_mode: true\n")
    write_text(out / "model_card.md", "# Model Card\n\nSmoke fixture model. Not for clinical deployment.\n")
    write_text(out / "data_card.md", "# Data Card\n\nUses synthetic fixture data only.\n")
    return metrics

