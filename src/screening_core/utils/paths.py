"""Path validation helpers."""

from __future__ import annotations

from pathlib import Path


def validate_optional_path(path: str | None, must_exist: bool = False) -> bool:
    """Return whether an optional path is acceptable for the current mode."""

    if not path:
        return True
    return Path(path).exists() if must_exist else True


def ensure_dir(path: str | Path) -> Path:
    """Create and return a directory path."""

    target = Path(path)
    target.mkdir(parents=True, exist_ok=True)
    return target

