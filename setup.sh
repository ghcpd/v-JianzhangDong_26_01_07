#!/bin/bash

# Setup script for Linux/macOS environments
# This script sets up the Python environment and installs dependencies

set -e  # Exit on error

echo "========================================="
echo "Setting up Python environment..."
echo "========================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python3 is not installed. Please install Python3 first."
    exit 1
fi

echo "Python version: $(python3 --version)"

# Create virtual environment
echo "Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "Virtual environment created."
else
    echo "Virtual environment already exists."
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "Installing dependencies from requirements.txt..."
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
    echo "Dependencies installed successfully."
else
    echo "ERROR: requirements.txt not found."
    exit 1
fi

# Create logs directory if it doesn't exist
if [ ! -d "logs" ]; then
    mkdir -p logs
    echo "Created logs directory."
fi

echo "========================================="
echo "Setup completed successfully!"
echo "========================================="
echo ""
echo "To activate the virtual environment, run:"
echo "  source venv/bin/activate"
echo ""
echo "To run linting tests, execute:"
echo "  bash run_test.sh"
echo ""
echo "To run automatic tests with auto_test.py, execute:"
echo "  python auto_test.py"
