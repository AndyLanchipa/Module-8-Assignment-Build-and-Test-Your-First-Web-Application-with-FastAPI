"""
Unit tests for operations.py

Tests all arithmetic functions in isolation to ensure they work correctly
with various inputs including edge cases.
"""
import pytest
import logging
from operations import add, subtract, multiply, divide, power, modulo

# Disable logging during tests to keep output clean
logging.disable(logging.CRITICAL)

class TestAddition:
    """Test cases for the add function"""
    
    def test_add_positive_numbers(self):
        """Test addition of positive numbers"""
        assert add(2, 3) == 5
        assert add(10, 15) == 25
        assert add(1.5, 2.5) == 4.0
    
    def test_add_negative_numbers(self):
        """Test addition of negative numbers"""
        assert add(-2, -3) == -5
        assert add(-10, -15) == -25
        assert add(-1.5, -2.5) == -4.0
    
    def test_add_positive_and_negative(self):
        """Test addition of positive and negative numbers"""
        assert add(5, -3) == 2
        assert add(-5, 3) == -2
        assert add(10, -10) == 0
    
    def test_add_with_zero(self):
        """Test addition with zero"""
        assert add(0, 0) == 0
        assert add(5, 0) == 5
        assert add(0, 5) == 5
        assert add(-5, 0) == -5
    
    def test_add_large_numbers(self):
        """Test addition with large numbers"""
        assert add(1000000, 2000000) == 3000000
        assert add(1e10, 2e10) == 3e10

class TestSubtraction:
    """Test cases for the subtract function"""
    
    def test_subtract_positive_numbers(self):
        """Test subtraction of positive numbers"""
        assert subtract(5, 3) == 2
        assert subtract(10, 4) == 6
        assert subtract(3.5, 1.5) == 2.0
    
    def test_subtract_negative_numbers(self):
        """Test subtraction of negative numbers"""
        assert subtract(-5, -3) == -2
        assert subtract(-3, -5) == 2
        assert subtract(-1.5, -2.5) == 1.0
    
    def test_subtract_positive_and_negative(self):
        """Test subtraction with mixed positive and negative numbers"""
        assert subtract(5, -3) == 8
        assert subtract(-5, 3) == -8
        assert subtract(0, 5) == -5
    
    def test_subtract_with_zero(self):
        """Test subtraction with zero"""
        assert subtract(0, 0) == 0
        assert subtract(5, 0) == 5
        assert subtract(0, 5) == -5
    
    def test_subtract_same_numbers(self):
        """Test subtraction of identical numbers"""
        assert subtract(5, 5) == 0
        assert subtract(-3, -3) == 0
        assert subtract(0, 0) == 0

class TestMultiplication:
    """Test cases for the multiply function"""
    
    def test_multiply_positive_numbers(self):
        """Test multiplication of positive numbers"""
        assert multiply(2, 3) == 6
        assert multiply(4, 5) == 20
        assert multiply(1.5, 2) == 3.0
    
    def test_multiply_negative_numbers(self):
        """Test multiplication of negative numbers"""
        assert multiply(-2, -3) == 6
        assert multiply(-4, -5) == 20
        assert multiply(-1.5, -2) == 3.0
    
    def test_multiply_positive_and_negative(self):
        """Test multiplication with mixed positive and negative numbers"""
        assert multiply(2, -3) == -6
        assert multiply(-4, 5) == -20
        assert multiply(-1.5, 2) == -3.0
    
    def test_multiply_by_zero(self):
        """Test multiplication by zero"""
        assert multiply(5, 0) == 0
        assert multiply(0, 5) == 0
        assert multiply(0, 0) == 0
        assert multiply(-5, 0) == 0
    
    def test_multiply_by_one(self):
        """Test multiplication by one"""
        assert multiply(5, 1) == 5
        assert multiply(1, 5) == 5
        assert multiply(-3, 1) == -3
        assert multiply(1, -3) == -3

class TestDivision:
    """Test cases for the divide function"""
    
    def test_divide_positive_numbers(self):
        """Test division of positive numbers"""
        assert divide(6, 2) == 3
        assert divide(15, 3) == 5
        assert divide(7.5, 2.5) == 3.0
    
    def test_divide_negative_numbers(self):
        """Test division of negative numbers"""
        assert divide(-6, -2) == 3
        assert divide(-15, -3) == 5
        assert divide(-7.5, -2.5) == 3.0
    
    def test_divide_positive_and_negative(self):
        """Test division with mixed positive and negative numbers"""
        assert divide(6, -2) == -3
        assert divide(-15, 3) == -5
        assert divide(-7.5, 2.5) == -3.0
    
    def test_divide_by_one(self):
        """Test division by one"""
        assert divide(5, 1) == 5
        assert divide(-3, 1) == -3
        assert divide(0, 1) == 0
    
    def test_divide_zero_by_number(self):
        """Test dividing zero by a number"""
        assert divide(0, 5) == 0
        assert divide(0, -3) == 0
        assert divide(0, 1) == 0
    
    def test_divide_by_zero_raises_error(self):
        """Test that division by zero raises ValueError"""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(5, 0)
        
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(-3, 0)
        
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(0, 0)
    
    def test_divide_fractional_result(self):
        """Test division that results in fractions"""
        assert divide(1, 3) == pytest.approx(0.3333333333333333)
        assert divide(2, 3) == pytest.approx(0.6666666666666666)
        assert divide(1, 7) == pytest.approx(0.14285714285714285)

class TestPower:
    """Test cases for the power function"""
    
    def test_power_positive_numbers(self):
        """Test power with positive numbers"""
        assert power(2, 3) == 8
        assert power(3, 2) == 9
        assert power(5, 2) == 25
        assert power(10, 3) == 1000
    
    def test_power_with_zero_exponent(self):
        """Test power with zero exponent"""
        assert power(5, 0) == 1
        assert power(-3, 0) == 1
        assert power(0, 0) == 1
    
    def test_power_with_one_exponent(self):
        """Test power with exponent of one"""
        assert power(5, 1) == 5
        assert power(-3, 1) == -3
        assert power(0, 1) == 0
    
    def test_power_negative_base(self):
        """Test power with negative base"""
        assert power(-2, 2) == 4
        assert power(-2, 3) == -8
        assert power(-3, 2) == 9
    
    def test_power_negative_exponent(self):
        """Test power with negative exponent"""
        assert power(2, -2) == 0.25
        assert power(4, -1) == 0.25
        assert power(10, -2) == 0.01
    
    def test_power_fractional_exponent(self):
        """Test power with fractional exponent"""
        assert power(9, 0.5) == 3.0
        assert power(8, 1/3) == pytest.approx(2.0)
        assert power(16, 0.25) == 2.0
    
    def test_power_zero_base(self):
        """Test power with zero base"""
        assert power(0, 1) == 0
        assert power(0, 2) == 0
        assert power(0, 10) == 0

class TestModulo:
    """Test cases for the modulo function"""
    
    def test_modulo_positive_numbers(self):
        """Test modulo with positive numbers"""
        assert modulo(10, 3) == 1
        assert modulo(15, 4) == 3
        assert modulo(20, 6) == 2
        assert modulo(7, 7) == 0
    
    def test_modulo_negative_numbers(self):
        """Test modulo with negative numbers"""
        assert modulo(-10, 3) == 2
        assert modulo(10, -3) == -2
        assert modulo(-10, -3) == -1
    
    def test_modulo_with_larger_divisor(self):
        """Test modulo where dividend is smaller than divisor"""
        assert modulo(3, 5) == 3
        assert modulo(2, 10) == 2
        assert modulo(1, 7) == 1
    
    def test_modulo_even_division(self):
        """Test modulo where result is zero"""
        assert modulo(10, 5) == 0
        assert modulo(12, 4) == 0
        assert modulo(15, 3) == 0
    
    def test_modulo_by_zero_raises_error(self):
        """Test that modulo by zero raises ValueError"""
        with pytest.raises(ValueError, match="Cannot perform modulo with zero divisor"):
            modulo(5, 0)
        
        with pytest.raises(ValueError, match="Cannot perform modulo with zero divisor"):
            modulo(-3, 0)
        
        with pytest.raises(ValueError, match="Cannot perform modulo with zero divisor"):
            modulo(0, 0)
    
    def test_modulo_zero_dividend(self):
        """Test modulo with zero dividend"""
        assert modulo(0, 5) == 0
        assert modulo(0, -3) == 0
        assert modulo(0, 1) == 0
    
    def test_modulo_fractional_numbers(self):
        """Test modulo with fractional numbers"""
        assert modulo(5.5, 2) == pytest.approx(1.5)
        assert modulo(7.8, 2.5) == pytest.approx(0.3, abs=1e-10)
        assert modulo(10.7, 3.2) == pytest.approx(1.1, abs=1e-10)
