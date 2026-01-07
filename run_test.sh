#!/usr/bin/env bash
set -euo pipefail

# Run linters and tests
echo "Running flake8..."
flake8 --max-line-length 88

echo "Running pytest..."
pytest -q

echo "All tests and linters passed."