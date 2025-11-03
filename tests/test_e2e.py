"""
End-to-end tests using Playwright

Tests the complete user workflow by simulating real user interactions
with the web interface through a browser.
"""
import pytest
import asyncio
import time
import subprocess
import threading
import requests
import socket
from playwright.async_api import async_playwright, Page, Browser
from playwright.sync_api import sync_playwright

def find_free_port():
    """Find a free port to use for testing"""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('', 0))
        s.listen(1)
        port = s.getsockname()[1]
    return port

class TestCalculatorE2E:
    """End-to-end tests for the calculator web interface"""
    
    @classmethod
    def setup_class(cls):
        """Start the FastAPI server before running tests"""
        import uvicorn
        import threading
        from main import app
        
        # Find a free port
        cls.test_port = find_free_port()
        cls.base_url = f"http://127.0.0.1:{cls.test_port}"
        
        # Start server in a separate thread
        def run_server():
            uvicorn.run(app, host="127.0.0.1", port=cls.test_port, log_level="critical")
        
        cls.server_thread = threading.Thread(target=run_server, daemon=True)
        cls.server_thread.start()
        
        # Wait for server to start
        max_retries = 30
        for i in range(max_retries):
            try:
                response = requests.get(f"{cls.base_url}/health", timeout=1)
                if response.status_code == 200:
                    break
            except:
                time.sleep(1)
        else:
            raise Exception("Server failed to start")
    
    def test_calculator_interface_loads(self):
        """Test that the calculator interface loads correctly"""
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(self.base_url)
            
            # Check that the page title is correct
            if "FastAPI Calculator" not in page.title():
                raise AssertionError(f"Expected 'FastAPI Calculator' in title, got: {page.title()}")
            
            # Check that form elements are present
            if not page.locator("#operandA").is_visible():
                raise AssertionError("Operand A input not visible")
            if not page.locator("#operandB").is_visible():
                raise AssertionError("Operand B input not visible")
            if not page.locator("#operation").is_visible():
                raise AssertionError("Operation select not visible")
            if not page.locator("button[type='submit']").is_visible():
                raise AssertionError("Submit button not visible")
            
            browser.close()
    
    def test_addition_calculation(self):
        """Test performing an addition calculation through the UI"""
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(self.base_url)
            
            # Fill in the form for addition
            page.fill("#operandA", "15")
            page.select_option("#operation", "add")
            page.fill("#operandB", "25")
            
            # Submit the form
            page.click("button[type='submit']")
            
            # Wait for result to appear
            page.wait_for_selector("#result", state="visible")
            
            # Check the result
            result_text = page.locator("#result").inner_text()
            if "15 + 25 = 40" not in result_text:
                raise AssertionError(f"Expected '15 + 25 = 40' in result, got: {result_text}")
            
            # Check that history is updated
            history_text = page.locator("#historyList").inner_text()
            if "15 + 25 = 40" not in history_text:
                raise AssertionError(f"Expected '15 + 25 = 40' in history, got: {history_text}")
            
            browser.close()
    
    def test_subtraction_calculation(self):
        """Test performing a subtraction calculation through the UI"""
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(self.base_url)
            
            # Fill in the form for subtraction
            page.fill("#operandA", "50")
            page.select_option("#operation", "subtract")
            page.fill("#operandB", "20")
            
            # Submit the form
            page.click("button[type='submit']")
            
            # Wait for result to appear
            page.wait_for_selector("#result", state="visible")
            
            # Check the result
            result_text = page.locator("#result").inner_text()
            if "50 - 20 = 30" not in result_text:
                raise AssertionError(f"Expected '50 - 20 = 30' in result, got: {result_text}")
            
            browser.close()
    
    def test_multiplication_calculation(self):
        """Test performing a multiplication calculation through the UI"""
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(self.base_url)
            
            # Fill in the form for multiplication
            page.fill("#operandA", "7")
            page.select_option("#operation", "multiply")
            page.fill("#operandB", "8")
            
            # Submit the form
            page.click("button[type='submit']")
            
            # Wait for result to appear
            page.wait_for_selector("#result", state="visible")
            
            # Check the result
            result_text = page.locator("#result").inner_text()
            if "7 × 8 = 56" not in result_text:
                raise AssertionError(f"Expected '7 × 8 = 56' in result, got: {result_text}")
            
            browser.close()
    
    def test_division_calculation(self):
        """Test performing a division calculation through the UI"""
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(self.base_url)
            
            # Fill in the form for division
            page.fill("#operandA", "100")
            page.select_option("#operation", "divide")
            page.fill("#operandB", "4")
            
            # Submit the form
            page.click("button[type='submit']")
            
            # Wait for result to appear
            page.wait_for_selector("#result", state="visible")
            
            # Check the result
            result_text = page.locator("#result").inner_text()
            if "100 ÷ 4 = 25" not in result_text:
                raise AssertionError(f"Expected '100 ÷ 4 = 25' in result, got: {result_text}")
            
            browser.close()
    
    def test_power_calculation(self):
        """Test performing a power calculation through the UI"""
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(self.base_url)
            
            # Fill in the form for power
            page.fill("#operandA", "3")
            page.select_option("#operation", "power")
            page.fill("#operandB", "4")
            
            # Submit the form
            page.click("button[type='submit']")
            
            # Wait for result to appear
            page.wait_for_selector("#result", state="visible")
            
            # Check the result
            result_text = page.locator("#result").inner_text()
            if "3 ^ 4 = 81" not in result_text:
                raise AssertionError(f"Expected '3 ^ 4 = 81' in result, got: {result_text}")
            
            browser.close()
    
    def test_modulo_calculation(self):
        """Test performing a modulo calculation through the UI"""
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(self.base_url)
            
            # Fill in the form for modulo
            page.fill("#operandA", "17")
            page.select_option("#operation", "modulo")
            page.fill("#operandB", "5")
            
            # Submit the form
            page.click("button[type='submit']")
            
            # Wait for result to appear
            page.wait_for_selector("#result", state="visible")
            
            # Check the result
            result_text = page.locator("#result").inner_text()
            if "17 % 5 = 2" not in result_text:
                raise AssertionError(f"Expected '17 % 5 = 2' in result, got: {result_text}")
            
            browser.close()
    
    def test_division_by_zero_error(self):
        """Test that division by zero shows an error message"""
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(self.base_url)
            
            # Fill in the form for division by zero
            page.fill("#operandA", "10")
            page.select_option("#operation", "divide")
            page.fill("#operandB", "0")
            
            # Submit the form
            page.click("button[type='submit']")
            
            # Wait for result to appear
            page.wait_for_selector("#result", state="visible")
            
            # Check that error message is shown
            result_element = page.locator("#result")
            if not result_element.is_visible():
                raise AssertionError("Result element should be visible")
            
            # Check that the result has error styling
            class_attr = result_element.get_attribute("class")
            if "error" not in class_attr:
                raise AssertionError(f"Expected 'error' class, got: {class_attr}")
            
            # Check error message content
            result_text = result_element.inner_text()
            if "Cannot divide by zero" not in result_text:
                raise AssertionError(f"Expected 'Cannot divide by zero' in result, got: {result_text}")
            
            browser.close()
    
    def test_modulo_by_zero_error(self):
        """Test that modulo by zero shows an error message"""
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto("http://127.0.0.1:8000")
            
            # Fill in the form for modulo by zero
            page.fill("#operandA", "10")
            page.select_option("#operation", "modulo")
            page.fill("#operandB", "0")
            
            # Submit the form
            page.click("button[type='submit']")
            
            # Wait for result to appear
            page.wait_for_selector("#result", state="visible")
            
            # Check that error message is shown
            result_element = page.locator("#result")
            assert "error" in result_element.get_attribute("class")
            
            result_text = result_element.inner_text()
            assert "Cannot perform modulo with zero divisor" in result_text
            
            browser.close()
    
    def test_invalid_operation_selection(self):
        """Test that submitting without selecting an operation shows error"""
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto("http://127.0.0.1:8000")
            
            # Fill in numbers but don't select operation
            page.fill("#operandA", "10")
            page.fill("#operandB", "5")
            
            # Submit the form
            page.click("button[type='submit']")
            
            # Wait a bit for JavaScript to process
            page.wait_for_timeout(1000)
            
            # Check if result element becomes visible, if not, that's expected for validation
            result_element = page.locator("#result")
            if result_element.is_visible():
                # Check that error message is shown
                assert "error" in result_element.get_attribute("class")
                result_text = result_element.inner_text()
                assert "Please select an operation" in result_text
            else:
                # Form validation prevented submission - this is also valid
                pass
            
            browser.close()
    
    def test_calculation_history(self):
        """Test that calculation history is maintained correctly"""
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto("http://127.0.0.1:8000")
            
            # Perform multiple calculations
            calculations = [
                ("5", "add", "3", "5 + 3 = 8"),
                ("10", "multiply", "2", "10 × 2 = 20"),
                ("15", "subtract", "7", "15 - 7 = 8")
            ]
            
            for i, (a, op, b, expected) in enumerate(calculations):
                # Clear previous values
                page.fill("#operandA", "")
                page.select_option("#operation", "")
                page.fill("#operandB", "")
                
                # Fill new values
                page.fill("#operandA", a)
                page.select_option("#operation", op)
                page.fill("#operandB", b)
                page.click("button[type='submit']")
                
                # Wait for result
                page.wait_for_selector("#result", state="visible")
                
                # Wait a bit for the UI to update
                page.wait_for_timeout(500)
                
                # Check that current result is correct
                result_text = page.locator("#result").inner_text()
                assert expected in result_text
            
            # Check that all calculations are in history
            page.wait_for_timeout(1000)  # Give time for history to update
            history_text = page.locator("#historyList").inner_text()
            for _, _, _, expected in calculations:
                assert expected in history_text
            
            browser.close()
    
    def test_decimal_number_calculations(self):
        """Test calculations with decimal numbers"""
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto("http://127.0.0.1:8000")
            
            # Test decimal addition
            page.fill("#operandA", "2.5")
            page.select_option("#operation", "add")
            page.fill("#operandB", "3.7")
            
            page.click("button[type='submit']")
            page.wait_for_selector("#result", state="visible")
            
            result_text = page.locator("#result").inner_text()
            assert "2.5 + 3.7 = 6.2" in result_text
            
            browser.close()
    
    def test_negative_number_calculations(self):
        """Test calculations with negative numbers"""
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto("http://127.0.0.1:8000")
            
            # Test negative number multiplication
            page.fill("#operandA", "-5")
            page.select_option("#operation", "multiply")
            page.fill("#operandB", "4")
            
            page.click("button[type='submit']")
            page.wait_for_selector("#result", state="visible")
            
            result_text = page.locator("#result").inner_text()
            assert "-5 × 4 = -20" in result_text
            
            browser.close()
    
    def test_form_validation(self):
        """Test HTML5 form validation"""
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto("http://127.0.0.1:8000")
            
            # Try to submit with empty first field
            page.select_option("#operation", "add")
            page.fill("#operandB", "5")
            
            # The browser should prevent submission due to required field
            page.click("button[type='submit']")
            
            # Result should not appear because form validation prevents submission
            result_element = page.locator("#result")
            assert not result_element.is_visible() or result_element.inner_text() == ""
            
            browser.close()
    
    def test_responsive_design_elements(self):
        """Test that UI elements are properly styled and responsive"""
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto("http://127.0.0.1:8000")
            
            # Check that main container exists and is styled
            container = page.locator(".container")
            assert container.is_visible()
            
            # Check that form elements have proper styling
            form_groups = page.locator(".form-group")
            assert form_groups.count() >= 3  # Should have at least 3 form groups
            
            # Check that history section exists
            history_section = page.locator(".history")
            assert history_section.is_visible()
            
            browser.close()
