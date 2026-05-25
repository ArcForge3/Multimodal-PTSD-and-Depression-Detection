#!/usr/bin/env bash
set -euo pipefail
PYTHONPATH=src:. python3 -m inference.batch_infer --config configs/inference/local_batch.yaml --output /tmp/ptsd_depression_predictions.jsonl
