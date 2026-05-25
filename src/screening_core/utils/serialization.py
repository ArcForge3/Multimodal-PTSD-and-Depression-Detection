"""Serialization helpers for model artifacts."""

from __future__ import annotations

import pickle
from pathlib import Path
from typing import Any


def save_pickle(path: str | Path, obj: Any) -> None:
    """Save a Python object as pickle."""

    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("wb") as handle:
        pickle.dump(obj, handle)


def load_pickle(path: str | Path) -> Any:
    """Load a Python pickle artifact."""

    with Path(path).open("rb") as handle:
        return pickle.load(handle)

