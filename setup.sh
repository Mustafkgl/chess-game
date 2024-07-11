#!/bin/bash
# Chess Game Setup Script for Linux/macOS

echo "========================================="
echo "Chess Game - Setup Script"
echo "========================================="
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed."
    echo "Please install Python 3.8 or later and try again."
    exit 1
fi

echo "Python version:"
python3 --version