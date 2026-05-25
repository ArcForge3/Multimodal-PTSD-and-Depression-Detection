"""Build or validate a training manifest."""

from __future__ import annotations

from screening_core.data.manifest import build_demo_manifest, validate_manifest_rows
from screening_core.utils.io import write_json


def main() -> None:
    """Build a demo manifest and validate it."""

    rows = build_demo_manifest()
    validate_manifest_rows(rows)
    write_json("outputs/manifest.demo.json", rows)
    print("validated demo manifest with", len(rows), "rows")


if __name__ == "__main__":
    main()

