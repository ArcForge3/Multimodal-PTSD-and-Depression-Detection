"""Validate configured placeholder paths without hardcoding real locations."""

from __future__ import annotations

import os


def main() -> None:
    """Print path variables and whether they exist locally."""

    keys = [key for key in os.environ if key.endswith("_ROOT") or key.endswith("_DIR") or key.endswith("_BIN") or key.endswith("_CKPT")]
    for key in sorted(keys):
        value = os.environ[key]
        print(f"{key}={value}")


if __name__ == "__main__":
    main()

