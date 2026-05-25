"""Batch inference command."""

from __future__ import annotations

import argparse

from screening_core.inference.batch import run_demo_batch
from screening_core.utils.io import write_text


def main() -> None:
    """Run demo batch inference and write JSONL output."""

    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/inference/local_batch.yaml")
    parser.add_argument("--manifest", default=None)
    parser.add_argument("--output", default="outputs/inference/predictions.jsonl")
    parser.add_argument("overrides", nargs="*")
    args = parser.parse_args()
    result = run_demo_batch()
    import json

    write_text(args.output, json.dumps(result, sort_keys=True) + "\n")
    print(result)


if __name__ == "__main__":
    main()

