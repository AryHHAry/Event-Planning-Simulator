#!/bin/bash

# Event Planning Simulator - Setup Script
# Author: Ary HH (aryhharyanto@proton.me)
# Version: 1.0.0

set -e  # Exit on error

echo "=========================================="
echo "Event Planning Simulator - Setup"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
required_version="3.8.0"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" = "$required_version" ]; then 
    echo "✓ Python $python_version detected (>= 3.8 required)"
else
    echo "✗ Error: Python 3.8 or higher is required"
    echo "  Current version: $python_version"
    exit 1
fi

echo ""

# Check if pip is installed
echo "Checking pip..."
if command -v pip3 &> /dev/null; then
    echo "✓ pip3 is installed"
else
    echo "✗ Error: pip3 is not installed"
    echo "  Please install pip3 first"
    exit 1
fi

echo ""

# Create virtual environment
echo "Creating virtual environment..."
if [ -d "venv" ]; then
    echo "  Virtual environment already exists"
    read -p "  Do you want to recreate it? (y/N): " recreate
    if [ "$recreate" = "y" ] || [ "$recreate" = "Y" ]; then
        rm -rf venv
        python3 -m venv venv
        echo "✓ Virtual environment recreated"
    else
        echo "  Using existing virtual environment"
    fi
else
    python3 -m venv venv
    echo "✓ Virtual environment created"
fi

echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"

echo ""

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip > /dev/null 2>&1
echo "✓ pip upgraded"

echo ""

# Install dependencies
echo "Installing dependencies..."
echo "  This may take a few minutes..."
pip install -r requirements.txt > /dev/null 2>&1
echo "✓ Dependencies installed"

echo ""

# Create .streamlit directory if not exists
if [ ! -d ".streamlit" ]; then
    echo "Creating .streamlit directory..."
    mkdir .streamlit
    echo "✓ .streamlit directory created"
fi

# Check if config.toml exists
if [ ! -f ".streamlit/config.toml" ]; then
    echo "Creating Streamlit config..."
    cat > .streamlit/config.toml << EOF
[theme]
primaryColor="#1f77b4"
backgroundColor="#ffffff"
secondaryBackgroundColor="#f0f2f6"
textColor="#262730"
font="sans serif"

[server]
headless = true
port = 8501
enableCORS = false
enableXsrfProtection = true

[browser]
gatherUsageStats = false
EOF
    echo "✓ Streamlit config created"
fi

echo ""

# Create data directory if not exists
if [ ! -d "data" ]; then
    echo "Creating data directory..."
    mkdir data
    echo "✓ data directory created"
fi

echo ""

# Test import
echo "Testing imports..."
python3 << EOF
try:
    import streamlit
    import pandas
    import numpy
    import matplotlib
    import plotly
    from pulp import LpMaximize
    from fpdf import FPDF
    print("✓ All imports successful")
except ImportError as e:
    print(f"✗ Import error: {e}")
    exit(1)
EOF

echo ""

echo "=========================================="
echo "Setup completed successfully!"
echo "=========================================="
echo ""
echo "To run the application:"
echo ""
echo "  1. Activate virtual environment:"
echo "     source venv/bin/activate"
echo ""
echo "  2. Run Streamlit:"
echo "     streamlit run app.py"
echo ""
echo "  3. Open browser at:"
echo "     http://localhost:8501"
echo ""
echo "For more information, see README.md"
echo ""
echo "=========================================="
echo "Created by Ary HH (aryhharyanto@proton.me)"
echo "=========================================="
