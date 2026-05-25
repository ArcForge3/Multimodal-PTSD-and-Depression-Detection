"""Run the full smoke training flow."""

from __future__ import annotations

import argparse

from screening_core.data.manifest import build_demo_manifest, validate_manifest_rows
from screening_core.data.splits import enforce_person_level_splits
from screening_core.training.export import export_bundle
from screening_core.training.trainer import train_smoke


def main() -> None:
    """Validate config, train fixture models, calibrate, and export."""

    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/default.yaml")
    parser.add_argument("overrides", nargs="*")
    parser.parse_args()
    rows = build_demo_manifest()
    validate_manifest_rows(rows)
    enforce_person_level_splits(rows)
    train_smoke("outputs/runs/full_smoke", "multitask")
    manifest = export_bundle("outputs/exported_bundle")
    print({"status": "ok", "bundle": manifest["model_version"]})


if __name__ == "__main__":
    main()

