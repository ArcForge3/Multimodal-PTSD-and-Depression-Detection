#!/usr/bin/env bash
set -euo pipefail
echo "Set dataset/model/tool paths in .env; this script does not download protected resources."
env | grep -E 'ROOT|MODEL_DIR|OPENFACE|OPENSMILE|CKPT' || true

