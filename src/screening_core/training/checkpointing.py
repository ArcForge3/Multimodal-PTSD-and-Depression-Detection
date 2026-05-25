"""Checkpoint helpers."""

from __future__ import annotations

from pathlib import Path

from screening_core.utils.io import read_json, write_json


def save_checkpoint(path: str | Path, state: dict) -> None:
    """Save a JSON checkpoint for smoke training."""

    write_json(path, state)


def load_checkpoint(path: str | Path) -> dict:
    """Load a JSON checkpoint."""

    return read_json(path)

