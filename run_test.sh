#!/usr/bin/env bash
set -euo pipefail

# Run linters and unit tests (Linux / macOS)
python -m ruff .
python -m black --check .
python -m isort --check-only .
python -m pytest -q
