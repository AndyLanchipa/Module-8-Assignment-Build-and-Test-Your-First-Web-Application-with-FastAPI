#!/bin/bash

# FastAPI Calculator Test Runner
# This script runs all tests and generates coverage reports

echo "FastAPI Calculator - Test Runner"
echo "================================="

# Activate virtual environment
echo "Activating virtual environment..."
source calculator_env/bin/activate

# Install coverage if not already installed
echo "Installing coverage tools..."
pip install coverage pytest-cov -q

echo ""
echo "Running Unit Tests..."
echo "---------------------"
pytest tests/test_operations.py -v --cov=operations --cov-report=term-missing

echo ""
echo "Running Integration Tests..."
echo "----------------------------"
pytest tests/test_integration.py -v --cov=main --cov-append --cov-report=term-missing

echo ""
echo "Running End-to-End Tests..."
echo "--------------------------"
pytest tests/test_e2e.py -v

echo ""
echo "Generating Complete Coverage Report..."
echo "------------------------------------"
coverage run -m pytest tests/test_operations.py tests/test_integration.py
coverage report -m
coverage html

echo ""
echo "Test Summary:"
echo "============="
echo "✓ Unit Tests: Testing individual functions in operations.py"
echo "✓ Integration Tests: Testing API endpoints and FastAPI integration"
echo "✓ End-to-End Tests: Testing complete user workflows with browser automation"
echo "✓ Coverage Report: Generated in htmlcov/ directory"
echo ""
echo "Open htmlcov/index.html in a browser to view detailed coverage report"
