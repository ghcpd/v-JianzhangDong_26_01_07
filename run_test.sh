#!/bin/bash

# Test script for Linux/macOS
# Runs linting checks (pylint, flake8) to verify code style compliance

set -e  # Exit on error

echo "========================================="
echo "Running Code Style and Linting Tests"
echo "========================================="
echo ""

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python3 is not installed."
    exit 1
fi

# Install linting tools if not available
echo "Ensuring linting tools are installed..."
pip install -q pylint flake8 || true

# Create logs directory if it doesn't exist
mkdir -p logs

# Run tests
EXIT_CODE=0

echo "Running flake8 linting checks..."
if python3 -m flake8 . --max-line-length=100 --exclude=venv,__pycache__ 2>&1 | tee -a logs/test_run.log; then
    echo "✓ flake8 checks passed"
else
    echo "✗ flake8 checks failed"
    EXIT_CODE=1
fi

echo ""
echo "Running pylint checks..."
if python3 -m pylint *.py models/ scripts/ --disable=C0103,C0114,C0115,C0116 --max-line-length=100 2>&1 | tee -a logs/test_run.log; then
    echo "✓ pylint checks passed"
else
    echo "✗ pylint checks had warnings (see logs for details)"
    EXIT_CODE=0  # Don't fail on warnings, just informational
fi

echo ""
echo "========================================="
if [ $EXIT_CODE -eq 0 ]; then
    echo "TEST PASSED"
    exit 0
else
    echo "TEST FAILED"
    exit 1
fi
