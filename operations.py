"""
Calculator operations module containing basic arithmetic functions.
"""
import logging

# Configure logging for operations
logger = logging.getLogger(__name__)

def add(a: float, b: float) -> float:
    """
    Add two numbers and return the result.
    
    Args:
        a (float): First number
        b (float): Second number
        
    Returns:
        float: Sum of a and b
    """
    result = a + b
    logger.info(f"Addition operation: {a} + {b} = {result}")
    return result

def subtract(a: float, b: float) -> float:
    """
    Subtract second number from first number and return the result.
    
    Args:
        a (float): First number
        b (float): Second number
        
    Returns:
        float: Difference of a and b
    """
    result = a - b
    logger.info(f"Subtraction operation: {a} - {b} = {result}")
    return result

def multiply(a: float, b: float) -> float:
    """
    Multiply two numbers and return the result.
    
    Args:
        a (float): First number
        b (float): Second number
        
    Returns:
        float: Product of a and b
    """
    result = a * b
    logger.info(f"Multiplication operation: {a} * {b} = {result}")
    return result

def divide(a: float, b: float) -> float:
    """
    Divide first number by second number and return the result.
    
    Args:
        a (float): First number (dividend)
        b (float): Second number (divisor)
        
    Returns:
        float: Quotient of a and b
        
    Raises:
        ValueError: If divisor is zero
    """
    if b == 0:
        logger.error(f"Division by zero attempted: {a} / {b}")
        raise ValueError("Cannot divide by zero")
    
    result = a / b
    logger.info(f"Division operation: {a} / {b} = {result}")
    return result

def power(a: float, b: float) -> float:
    """
    Raise first number to the power of second number.
    
    Args:
        a (float): Base number
        b (float): Exponent
        
    Returns:
        float: a raised to the power of b
    """
    result = a ** b
    logger.info(f"Power operation: {a} ^ {b} = {result}")
    return result

def modulo(a: float, b: float) -> float:
    """
    Return the remainder when first number is divided by second number.
    
    Args:
        a (float): First number (dividend)
        b (float): Second number (divisor)
        
    Returns:
        float: Remainder of a divided by b
        
    Raises:
        ValueError: If divisor is zero
    """
    if b == 0:
        logger.error(f"Modulo by zero attempted: {a} % {b}")
        raise ValueError("Cannot perform modulo with zero divisor")
    
    result = a % b
    logger.info(f"Modulo operation: {a} % {b} = {result}")
    return result
