#!/bin/bash

# Test script for Linux/macOS
# This script runs linting checks on the project

echo "Running linting tests..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found. Please run setup.sh first."
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Run flake8 linting
echo "Checking code style with flake8..."
flake8 --max-line-length=88 --exclude=venv .

# Check exit code
if [ $? -eq 0 ]; then
    echo "All tests passed!"
else
    echo "Tests failed. Please fix the issues above."
    exit 1
fi