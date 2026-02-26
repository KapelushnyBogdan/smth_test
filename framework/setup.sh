#!/bin/bash
# Mjolnir Framework Setup Script - Linux/Mac

echo "=== Mjolnir Framework Setup ==="
echo ""

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

echo "Python version: $(python3 --version)"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Check for .env file
if [ ! -f .env ]; then
    echo ""
    echo "Warning: .env file not found"
    echo "Copying .env.template to .env"
    cp .env.template .env
    echo "Please configure .env file with your settings"
fi

# Test connections
echo ""
echo "Testing connections..."
python3 -c "
from config.db_config import test_connection as test_db
from config.api_config import test_connection as test_api

print('Testing database connection...')
if test_db():
    print('✓ Database connection successful')
else:
    print('✗ Database connection failed - check your .env configuration')

print('Testing API connection...')
if test_api():
    print('✓ API connection successful')
else:
    print('✗ API connection failed - check your .env configuration')
" 2>/dev/null || echo "Connection tests skipped - configure .env first"

echo ""
echo "=== Setup Complete ==="
echo ""
echo "To activate the virtual environment, run:"
echo "  source venv/bin/activate"
echo ""
echo "To run tests:"
echo "  pytest tests/"
echo ""

# ---
# Update log:
# - 2026-02-26 22:18
