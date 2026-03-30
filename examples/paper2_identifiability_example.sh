#!/usr/bin/env bash
set -euo pipefail

python -m myopia_twin.cli.run_paper2 identifiability \
  --output-dir artifacts/examples/identifiability \
  --cohort-size 8 \
  --seed 7 \
  --forecast-visits 2 \
  --visit-interval-months 1 \
  --beta-c-library class_agnostic_default
