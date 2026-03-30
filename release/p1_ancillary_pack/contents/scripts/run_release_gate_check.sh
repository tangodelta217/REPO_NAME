#!/usr/bin/env bash
set -euo pipefail

PYTHONPATH="${PYTHONPATH:+$PYTHONPATH:}src" python -m myopia_twin.cli.check_release_posture "$@"
