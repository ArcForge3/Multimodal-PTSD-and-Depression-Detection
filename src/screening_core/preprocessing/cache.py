"""Content-hash based feature caching."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


def hash_payload(payload: Any) -> str:
    """Hash JSON-serializable payloads with stable key ordering."""

    data = json.dumps(payload, sort_keys=True, default=str).encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def file_hash(path: str | Path) -> str:
    """Compute a file content hash."""

    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def feature_cache_key(paths: list[str | None], config: dict) -> str:
    """Create a cache key from existing file hashes plus preprocessing config."""

    file_parts = []
    for path in paths:
        if path and Path(path).exists():
            file_parts.append(file_hash(path))
        else:
            file_parts.append(str(path))
    return hash_payload({"files": file_parts, "config": config})

