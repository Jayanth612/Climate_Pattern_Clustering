#!/bin/bash

# Climate Pattern Clustering - Frontend Startup Script
# Linux/Mac Shell Script

echo ""
echo "========================================"
echo "  Climate Pattern Clustering System"
echo "  Frontend Startup Script"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python3 is not installed"
    echo "Please install Python 3.7+ from python.org"
    exit 1
fi

# Get the script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

echo "[1] Checking virtual environment..."
if [ ! -d "venv" ]; then
    echo "[!] Virtual environment not found"
    echo "[2] Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to create virtual environment"
        exit 1
    fi
    echo "[✓] Virtual environment created"
else
    echo "[✓] Virtual environment found"
fi

echo ""
echo "[3] Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to activate virtual environment"
    exit 1
fi
echo "[✓] Virtual environment activated"

echo ""
echo "[4] Installing/updating dependencies..."
pip install -q --upgrade pip
pip install -q -r requirements.txt
if [ $? -ne 0 ]; then
    echo "WARNING: Some packages may not have installed correctly"
    echo "Attempting to continue..."
fi
echo "[✓] Dependencies installed"

echo ""
echo "========================================"
echo "  Starting Climate Pattern Clustering"
echo "  Frontend Server"
echo "========================================"
echo ""
echo "[✓] Opening web interface..."
echo ""
echo "The application will start on:"
echo "   → http://localhost:5000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

sleep 2

# Start the Flask application
python app.py
