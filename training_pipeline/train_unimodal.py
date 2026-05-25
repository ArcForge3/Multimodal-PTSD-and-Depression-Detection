"""Train one unimodal branch on fixture data."""

from __future__ import annotations

import argparse

from screening_core.training.trainer import train_smoke


def main() -> None:
    """Run smoke unimodal training."""

    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/train/unimodal_questionnaire.yaml")
    parser.add_argument("overrides", nargs="*")
    args = parser.parse_args()
    task = "questionnaire"
    if "audio" in args.config:
        task = "audio"
    elif "text" in args.config:
        task = "text"
    elif "video" in args.config:
        task = "video"
    metrics = train_smoke(f"outputs/runs/{task}_smoke", task)
    print(metrics)


if __name__ == "__main__":
    main()

