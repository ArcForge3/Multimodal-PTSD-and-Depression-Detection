"""Exported bundle loading."""

from __future__ import annotations

from pathlib import Path

from screening_core.utils.io import read_json


def load_bundle(bundle_path: str = "outputs/exported_bundle") -> dict:
    """Load an exported inference bundle manifest."""

    path = Path(bundle_path) / "bundle_manifest.json"
    return read_json(path) if path.exists() else {"model_version": "2026-05-25.local-dev", "artifacts": {}}

