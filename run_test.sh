#!/usr/bin/env bash
set -euo pipefail
echo "Running linter (flake8)" 
flake8 .
echo "Running unit tests (pytest)"
pytest -q
echo "All checks passed"
