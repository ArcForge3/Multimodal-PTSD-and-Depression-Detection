#!/usr/bin/env bash
set -euo pipefail
PYTHONPATH=src:. python3 -m training_pipeline.run_full_training --config configs/default.yaml
