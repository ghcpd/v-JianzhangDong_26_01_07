#!/bin/bash

# Setup script for Linux/macOS
# This script sets up the Python environment and installs dependencies

echo "Setting up Python environment..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Python3 is not installed. Please install Python 3.14 or later."
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Install flake8 for linting
pip install flake8

echo "Environment setup complete!"
echo "To activate the virtual environment in future sessions, run: source venv/bin/activate"