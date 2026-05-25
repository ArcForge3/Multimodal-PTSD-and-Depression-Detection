"""Small config loader with optional OmegaConf support."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any


def load_config(path: str | Path | None = None) -> dict[str, Any]:
    """Load YAML-like config when dependencies exist, otherwise return path metadata."""

    if path is None:
        return {}
    try:
        from omegaconf import OmegaConf

        cfg = OmegaConf.load(path)
        return OmegaConf.to_container(cfg, resolve=True)  # type: ignore[return-value]
    except Exception:
        return {"config_path": str(path)}


def env_bool(name: str, default: bool = False) -> bool:
    """Read a boolean environment variable."""

    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}

