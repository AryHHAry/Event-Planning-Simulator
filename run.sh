#!/bin/bash

# Event Planning Simulator - Deployment Script
# Author: Ary HH (aryhharyanto@proton.me)

echo "🎪 Event Planning Simulator - Deployment Script"
echo "================================================"
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Python version: $python_version"

if python3 -c "import sys; exit(0 if sys.version_info >= (3, 8) else 1)"; then
    echo "✅ Python version is compatible (3.8+)"
else
    echo "❌ Python 3.8 or higher is required"
    exit 1
fi

echo ""

# Install dependencies
echo "Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo ""

# Run the application
echo "Starting Event Planning Simulator..."
echo "Access the app at: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

streamlit run app.py
