#!/bin/bash
# Run script for Fixed Project

echo "=========================================="
echo "Fixed Project Setup"
echo "Mutable Default Arguments Bug - FIXED"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python --version
echo ""

# Install dependencies (if any)
echo "Installing dependencies..."
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
else
    echo "No dependencies to install"
fi
echo ""

# Run the main demonstration
echo "Running main demonstration..."
python main.py
echo ""

# Run tests
echo "Running test suite..."
python run_tests.py
echo ""

echo "=========================================="
echo "Validation Complete!"
echo "=========================================="
echo ""
echo "To run tests individually:"
echo "  - python tests/test_main.py"
echo ""
echo "To see demonstration:"
echo "  - python main.py"
echo ""
