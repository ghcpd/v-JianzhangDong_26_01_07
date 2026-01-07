#!/usr/bin/env bash
set -euo pipefail

mkdir -p logs

# Run unit tests
python -m pytest -q

# Run style checks
flake8 .