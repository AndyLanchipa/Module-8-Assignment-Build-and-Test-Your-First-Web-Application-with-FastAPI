#!/bin/bash

# FastAPI Calculator Development Server
# This script starts the development server with proper configuration

echo "FastAPI Calculator - Development Server"
echo "======================================="

# Activate virtual environment
echo "Activating virtual environment..."
source calculator_env/bin/activate

# Check if dependencies are installed
echo "Checking dependencies..."
python -c "import fastapi, uvicorn" 2>/dev/null || {
    echo "Dependencies not found. Installing..."
    pip install -r requirements.txt
}

echo ""
echo "Starting FastAPI Calculator on http://localhost:8000"
echo "API Documentation: http://localhost:8000/docs"
echo "Health Check: http://localhost:8000/health"
echo ""
echo "Press Ctrl+C to stop the server"
echo "================================="

# Start the server
python main.py
