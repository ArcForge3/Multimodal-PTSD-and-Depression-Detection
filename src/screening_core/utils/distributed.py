"""Minimal distributed-training helpers."""

from __future__ import annotations

import os


def is_rank_zero() -> bool:
    """Return true for the single writer/logging process."""

    return os.getenv("RANK", "0") == "0"


def world_size() -> int:
    """Return the distributed world size from environment variables."""

    return int(os.getenv("WORLD_SIZE", "1"))

