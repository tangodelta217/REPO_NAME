#!/usr/bin/env bash
set -euo pipefail

PYTHONPATH=src python -m myopia_twin.cli.report_patient \
  examples/patient_longitudinal_minimal.json \
  --output-dir artifacts/report_patient_example \
  --coarse-grid-points 5 \
  --refine-grid-points 5 \
  --counterfactual-horizon-months 12
