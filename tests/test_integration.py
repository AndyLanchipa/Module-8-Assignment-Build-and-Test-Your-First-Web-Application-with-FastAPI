"""
Integration tests for main.py

Tests all API endpoints to ensure they work correctly with the FastAPI framework
and return proper responses for various inputs.
"""
import pytest
import asyncio
import logging
from fastapi.testclient import TestClient
from main import app

# Disable logging during tests
logging.disable(logging.CRITICAL)

client = TestClient(app)

class TestHealthEndpoint:
    """Test cases for the health check endpoint"""
    
    def test_health_check(self):
        """Test health check endpoint returns correct status"""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "timestamp" in data

class TestCalculatorInterface:
    """Test cases for the web interface"""
    
    def test_get_calculator_interface(self):
        """Test that the calculator interface is served correctly"""
        response = client.get("/")
        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"]
        assert "FastAPI Calculator" in response.text
        assert "calculatorForm" in response.text

class TestAdditionEndpoint:
    """Test cases for the addition endpoint"""
    
    def test_add_positive_numbers(self):
        """Test addition of positive numbers via API"""
        response = client.post("/add", json={"a": 5, "b": 3})
        assert response.status_code == 200
        data = response.json()
        assert data["operation"] == "add"
        assert data["operand_a"] == 5
        assert data["operand_b"] == 3
        assert data["result"] == 8
        assert "timestamp" in data
    
    def test_add_negative_numbers(self):
        """Test addition of negative numbers via API"""
        response = client.post("/add", json={"a": -5, "b": -3})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == -8
    
    def test_add_with_zero(self):
        """Test addition with zero via API"""
        response = client.post("/add", json={"a": 10, "b": 0})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 10
    
    def test_add_fractional_numbers(self):
        """Test addition of fractional numbers via API"""
        response = client.post("/add", json={"a": 1.5, "b": 2.5})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 4.0
    
    def test_add_invalid_input(self):
        """Test addition endpoint with invalid input"""
        response = client.post("/add", json={"a": "invalid", "b": 3})
        assert response.status_code == 422
    
    def test_add_missing_parameters(self):
        """Test addition endpoint with missing parameters"""
        response = client.post("/add", json={"a": 5})
        assert response.status_code == 422

class TestSubtractionEndpoint:
    """Test cases for the subtraction endpoint"""
    
    def test_subtract_positive_numbers(self):
        """Test subtraction of positive numbers via API"""
        response = client.post("/subtract", json={"a": 10, "b": 3})
        assert response.status_code == 200
        data = response.json()
        assert data["operation"] == "subtract"
        assert data["operand_a"] == 10
        assert data["operand_b"] == 3
        assert data["result"] == 7
    
    def test_subtract_negative_result(self):
        """Test subtraction resulting in negative number via API"""
        response = client.post("/subtract", json={"a": 3, "b": 10})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == -7
    
    def test_subtract_negative_numbers(self):
        """Test subtraction of negative numbers via API"""
        response = client.post("/subtract", json={"a": -5, "b": -3})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == -2

class TestMultiplicationEndpoint:
    """Test cases for the multiplication endpoint"""
    
    def test_multiply_positive_numbers(self):
        """Test multiplication of positive numbers via API"""
        response = client.post("/multiply", json={"a": 4, "b": 5})
        assert response.status_code == 200
        data = response.json()
        assert data["operation"] == "multiply"
        assert data["operand_a"] == 4
        assert data["operand_b"] == 5
        assert data["result"] == 20
    
    def test_multiply_by_zero(self):
        """Test multiplication by zero via API"""
        response = client.post("/multiply", json={"a": 10, "b": 0})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 0
    
    def test_multiply_negative_numbers(self):
        """Test multiplication of negative numbers via API"""
        response = client.post("/multiply", json={"a": -3, "b": -4})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 12
    
    def test_multiply_positive_and_negative(self):
        """Test multiplication of positive and negative numbers via API"""
        response = client.post("/multiply", json={"a": 3, "b": -4})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == -12

class TestDivisionEndpoint:
    """Test cases for the division endpoint"""
    
    def test_divide_positive_numbers(self):
        """Test division of positive numbers via API"""
        response = client.post("/divide", json={"a": 15, "b": 3})
        assert response.status_code == 200
        data = response.json()
        assert data["operation"] == "divide"
        assert data["operand_a"] == 15
        assert data["operand_b"] == 3
        assert data["result"] == 5
    
    def test_divide_by_zero(self):
        """Test division by zero returns error via API"""
        response = client.post("/divide", json={"a": 10, "b": 0})
        assert response.status_code == 400
        data = response.json()
        assert "Cannot divide by zero" in data["detail"]
    
    def test_divide_negative_numbers(self):
        """Test division of negative numbers via API"""
        response = client.post("/divide", json={"a": -12, "b": -4})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 3
    
    def test_divide_fractional_result(self):
        """Test division resulting in fraction via API"""
        response = client.post("/divide", json={"a": 1, "b": 3})
        assert response.status_code == 200
        data = response.json()
        assert abs(data["result"] - 0.3333333333333333) < 1e-10

class TestPowerEndpoint:
    """Test cases for the power endpoint"""
    
    def test_power_positive_numbers(self):
        """Test power operation with positive numbers via API"""
        response = client.post("/power", json={"a": 2, "b": 3})
        assert response.status_code == 200
        data = response.json()
        assert data["operation"] == "power"
        assert data["operand_a"] == 2
        assert data["operand_b"] == 3
        assert data["result"] == 8
    
    def test_power_zero_exponent(self):
        """Test power operation with zero exponent via API"""
        response = client.post("/power", json={"a": 5, "b": 0})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 1
    
    def test_power_negative_base(self):
        """Test power operation with negative base via API"""
        response = client.post("/power", json={"a": -2, "b": 3})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == -8
    
    def test_power_fractional_exponent(self):
        """Test power operation with fractional exponent via API"""
        response = client.post("/power", json={"a": 9, "b": 0.5})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 3.0

class TestModuloEndpoint:
    """Test cases for the modulo endpoint"""
    
    def test_modulo_positive_numbers(self):
        """Test modulo operation with positive numbers via API"""
        response = client.post("/modulo", json={"a": 10, "b": 3})
        assert response.status_code == 200
        data = response.json()
        assert data["operation"] == "modulo"
        assert data["operand_a"] == 10
        assert data["operand_b"] == 3
        assert data["result"] == 1
    
    def test_modulo_by_zero(self):
        """Test modulo by zero returns error via API"""
        response = client.post("/modulo", json={"a": 10, "b": 0})
        assert response.status_code == 400
        data = response.json()
        assert "Cannot perform modulo with zero divisor" in data["detail"]
    
    def test_modulo_even_division(self):
        """Test modulo with even division via API"""
        response = client.post("/modulo", json={"a": 15, "b": 5})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 0
    
    def test_modulo_larger_divisor(self):
        """Test modulo where divisor is larger than dividend via API"""
        response = client.post("/modulo", json={"a": 3, "b": 7})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 3

class TestAPIResponseFormat:
    """Test cases for API response format consistency"""
    
    def test_response_format_consistency(self):
        """Test that all calculation endpoints return consistent response format"""
        endpoints_and_data = [
            ("/add", {"a": 5, "b": 3}),
            ("/subtract", {"a": 10, "b": 4}),
            ("/multiply", {"a": 3, "b": 7}),
            ("/divide", {"a": 20, "b": 4}),
            ("/power", {"a": 2, "b": 4}),
            ("/modulo", {"a": 17, "b": 5})
        ]
        
        for endpoint, test_data in endpoints_and_data:
            response = client.post(endpoint, json=test_data)
            assert response.status_code == 200
            data = response.json()
            
            # Check that all required fields are present
            required_fields = ["operation", "operand_a", "operand_b", "result", "timestamp"]
            for field in required_fields:
                assert field in data
            
            # Check that operands match input
            assert data["operand_a"] == test_data["a"]
            assert data["operand_b"] == test_data["b"]
            
            # Check that result is a number
            assert isinstance(data["result"], (int, float))
            
            # Check that timestamp is a string
            assert isinstance(data["timestamp"], str)

class TestErrorHandling:
    """Test cases for error handling across all endpoints"""
    
    def test_invalid_json_format(self):
        """Test endpoints with invalid JSON format"""
        endpoints = ["/add", "/subtract", "/multiply", "/divide", "/power", "/modulo"]
        
        for endpoint in endpoints:
            response = client.post(endpoint, data="invalid json")
            assert response.status_code == 422
    
    def test_missing_content_type(self):
        """Test endpoints without proper content type"""
        endpoints = ["/add", "/subtract", "/multiply", "/divide", "/power", "/modulo"]
        
        for endpoint in endpoints:
            # Send raw data without content-type header
            response = client.post(endpoint, content='{"a": 5, "b": 3}')
            # FastAPI may return 422 for invalid content type or 200 if it can parse the JSON
            assert response.status_code in [200, 422]
    
    def test_extra_parameters_ignored(self):
        """Test that extra parameters are ignored gracefully"""
        response = client.post("/add", json={"a": 5, "b": 3, "extra": "ignored"})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 8
