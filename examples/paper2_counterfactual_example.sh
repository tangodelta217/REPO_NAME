#!/usr/bin/env bash
set -euo pipefail

python -m myopia_twin.cli.run_paper2 counterfactual \
  --output-dir artifacts/examples/counterfactual \
  --regime D \
  --observed-visits 4 \
  --treatment-pattern switch \
  --adherence-known \
  --cohort-size 4 \
  --seed 11 \
  --horizon-months 12
