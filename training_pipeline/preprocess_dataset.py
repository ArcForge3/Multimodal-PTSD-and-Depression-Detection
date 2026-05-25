"""Preprocess dataset sessions with mocked external tools by default."""

from __future__ import annotations

from screening_core.data.manifest import build_demo_manifest
from screening_core.preprocessing.pipeline import preprocess_session
from screening_core.utils.io import write_json


def main() -> None:
    """Run mocked preprocessing for fixture sessions."""

    processed = [preprocess_session(row) for row in build_demo_manifest()]
    write_json("outputs/processed/demo_preprocessed.json", processed)
    print("preprocessed", len(processed), "sessions")


if __name__ == "__main__":
    main()

