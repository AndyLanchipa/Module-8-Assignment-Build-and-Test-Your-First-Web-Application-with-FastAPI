"""
FastAPI Calculator Application

A simple web-based calculator with basic arithmetic operations.
Provides REST API endpoints for mathematical calculations.
"""
import logging
import sys
from datetime import datetime
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Union
import uvicorn
from operations import add, subtract, multiply, divide, power, modulo

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('calculator.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

# FastAPI app instance
app = FastAPI(
    title="Calculator API",
    description="A simple calculator API with basic arithmetic operations",
    version="1.0.0"
)

# Pydantic models for request validation
class CalculationRequest(BaseModel):
    """Request model for calculator operations"""
    a: float
    b: float

class CalculationResponse(BaseModel):
    """Response model for calculator operations"""
    operation: str
    operand_a: float
    operand_b: float
    result: float
    timestamp: str

# HTML template for the web interface
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>FastAPI Calculator</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        .container {
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            max-width: 500px;
            width: 100%;
        }
        h1 {
            text-align: center;
            color: #333;
            margin-bottom: 30px;
        }
        .form-group {
            margin-bottom: 20px;
        }
        label {
            display: block;
            margin-bottom: 5px;
            font-weight: bold;
            color: #555;
        }
        input, select {
            width: 100%;
            padding: 12px;
            border: 2px solid #ddd;
            border-radius: 8px;
            font-size: 16px;
            box-sizing: border-box;
        }
        input:focus, select:focus {
            outline: none;
            border-color: #667eea;
        }
        button {
            width: 100%;
            padding: 12px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            cursor: pointer;
            transition: transform 0.2s;
        }
        button:hover {
            transform: translateY(-2px);
        }
        .result {
            margin-top: 20px;
            padding: 15px;
            background: #f8f9fa;
            border-radius: 8px;
            border-left: 4px solid #667eea;
        }
        .error {
            background: #f8d7da;
            border-left: 4px solid #dc3545;
            color: #721c24;
        }
        .history {
            margin-top: 30px;
            padding: 20px;
            background: #f8f9fa;
            border-radius: 8px;
            max-height: 300px;
            overflow-y: auto;
        }
        .history h3 {
            margin-top: 0;
            color: #333;
        }
        .history-item {
            padding: 8px;
            margin: 5px 0;
            background: white;
            border-radius: 5px;
            border-left: 3px solid #667eea;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>FastAPI Calculator</h1>
        <form id="calculatorForm">
            <div class="form-group">
                <label for="operandA">First Number:</label>
                <input type="number" id="operandA" step="any" required>
            </div>
            <div class="form-group">
                <label for="operation">Operation:</label>
                <select id="operation" required>
                    <option value="">Select Operation</option>
                    <option value="add">Addition (+)</option>
                    <option value="subtract">Subtraction (-)</option>
                    <option value="multiply">Multiplication (×)</option>
                    <option value="divide">Division (÷)</option>
                    <option value="power">Power (^)</option>
                    <option value="modulo">Modulo (%)</option>
                </select>
            </div>
            <div class="form-group">
                <label for="operandB">Second Number:</label>
                <input type="number" id="operandB" step="any" required>
            </div>
            <button type="submit">Calculate</button>
        </form>
        
        <div id="result" class="result" style="display: none;"></div>
        
        <div class="history">
            <h3>Calculation History</h3>
            <div id="historyList">No calculations yet</div>
        </div>
    </div>

    <script>
        let history = [];
        
        document.getElementById('calculatorForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const operandA = parseFloat(document.getElementById('operandA').value);
            const operandB = parseFloat(document.getElementById('operandB').value);
            const operation = document.getElementById('operation').value;
            
            if (!operation) {
                showResult('Please select an operation', true);
                return;
            }
            
            try {
                const response = await fetch(`/${operation}`, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        a: operandA,
                        b: operandB
                    })
                });
                
                const data = await response.json();
                
                if (response.ok) {
                    const resultText = `${data.operand_a} ${getOperationSymbol(data.operation)} ${data.operand_b} = ${data.result}`;
                    showResult(resultText);
                    addToHistory(data);
                } else {
                    showResult(data.detail || 'An error occurred', true);
                }
            } catch (error) {
                showResult('Network error: ' + error.message, true);
            }
        });
        
        function getOperationSymbol(operation) {
            const symbols = {
                'add': '+',
                'subtract': '-',
                'multiply': '×',
                'divide': '÷',
                'power': '^',
                'modulo': '%'
            };
            return symbols[operation] || operation;
        }
        
        function showResult(text, isError = false) {
            const resultDiv = document.getElementById('result');
            resultDiv.textContent = text;
            resultDiv.style.display = 'block';
            resultDiv.className = isError ? 'result error' : 'result';
        }
        
        function addToHistory(data) {
            history.unshift(data);
            if (history.length > 10) {
                history = history.slice(0, 10);
            }
            updateHistoryDisplay();
        }
        
        function updateHistoryDisplay() {
            const historyList = document.getElementById('historyList');
            if (history.length === 0) {
                historyList.innerHTML = 'No calculations yet';
                return;
            }
            
            historyList.innerHTML = history.map(item => {
                const symbol = getOperationSymbol(item.operation);
                return `<div class="history-item">${item.operand_a} ${symbol} ${item.operand_b} = ${item.result}</div>`;
            }).join('');
        }
    </script>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def get_calculator_interface():
    """Serve the calculator web interface"""
    logger.info("Calculator interface requested")
    return HTMLResponse(content=HTML_TEMPLATE)

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    logger.info("Health check requested")
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.post("/add", response_model=CalculationResponse)
async def add_numbers(request: CalculationRequest):
    """Add two numbers"""
    try:
        logger.info(f"Addition requested: {request.a} + {request.b}")
        result = add(request.a, request.b)
        return CalculationResponse(
            operation="add",
            operand_a=request.a,
            operand_b=request.b,
            result=result,
            timestamp=datetime.now().isoformat()
        )
    except Exception as e:
        logger.error(f"Error in addition: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/subtract", response_model=CalculationResponse)
async def subtract_numbers(request: CalculationRequest):
    """Subtract second number from first number"""
    try:
        logger.info(f"Subtraction requested: {request.a} - {request.b}")
        result = subtract(request.a, request.b)
        return CalculationResponse(
            operation="subtract",
            operand_a=request.a,
            operand_b=request.b,
            result=result,
            timestamp=datetime.now().isoformat()
        )
    except Exception as e:
        logger.error(f"Error in subtraction: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/multiply", response_model=CalculationResponse)
async def multiply_numbers(request: CalculationRequest):
    """Multiply two numbers"""
    try:
        logger.info(f"Multiplication requested: {request.a} * {request.b}")
        result = multiply(request.a, request.b)
        return CalculationResponse(
            operation="multiply",
            operand_a=request.a,
            operand_b=request.b,
            result=result,
            timestamp=datetime.now().isoformat()
        )
    except Exception as e:
        logger.error(f"Error in multiplication: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/divide", response_model=CalculationResponse)
async def divide_numbers(request: CalculationRequest):
    """Divide first number by second number"""
    try:
        logger.info(f"Division requested: {request.a} / {request.b}")
        result = divide(request.a, request.b)
        return CalculationResponse(
            operation="divide",
            operand_a=request.a,
            operand_b=request.b,
            result=result,
            timestamp=datetime.now().isoformat()
        )
    except Exception as e:
        logger.error(f"Error in division: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/power", response_model=CalculationResponse)
async def power_numbers(request: CalculationRequest):
    """Raise first number to the power of second number"""
    try:
        logger.info(f"Power operation requested: {request.a} ^ {request.b}")
        result = power(request.a, request.b)
        return CalculationResponse(
            operation="power",
            operand_a=request.a,
            operand_b=request.b,
            result=result,
            timestamp=datetime.now().isoformat()
        )
    except Exception as e:
        logger.error(f"Error in power operation: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/modulo", response_model=CalculationResponse)
async def modulo_numbers(request: CalculationRequest):
    """Calculate modulo of first number by second number"""
    try:
        logger.info(f"Modulo operation requested: {request.a} % {request.b}")
        result = modulo(request.a, request.b)
        return CalculationResponse(
            operation="modulo",
            operand_a=request.a,
            operand_b=request.b,
            result=result,
            timestamp=datetime.now().isoformat()
        )
    except Exception as e:
        logger.error(f"Error in modulo operation: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == "__main__":
    logger.info("Starting FastAPI Calculator application")
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
