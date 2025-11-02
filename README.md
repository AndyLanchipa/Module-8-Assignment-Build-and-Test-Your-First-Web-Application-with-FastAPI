# FastAPI Calculator

A modern, web-based calculator application built with FastAPI, featuring a responsive user interface and comprehensive testing suite.

## Features

- **Basic Arithmetic Operations**: Addition, subtraction, multiplication, division, power, and modulo
- **Modern Web Interface**: Clean, responsive design with real-time calculations
- **Comprehensive API**: RESTful endpoints for all calculator operations
- **Calculation History**: Track recent calculations in the web interface
- **Error Handling**: Proper error messages for invalid operations (division by zero, etc.)
- **Logging**: Comprehensive logging for operations and errors
- **Testing**: Unit tests, integration tests, and end-to-end tests with high coverage

## Technologies Used

- **Backend**: FastAPI, Python 3.9+
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Testing**: pytest, Playwright, httpx
- **CI/CD**: GitHub Actions
- **Logging**: Python's built-in logging module

## Project Structure

```
.
├── main.py                 # FastAPI application and web interface
├── operations.py           # Calculator operations and business logic
├── requirements.txt        # Python dependencies
├── pytest.ini            # pytest configuration
├── calculator.log         # Application logs (generated at runtime)
├── tests/                 # Test suite
│   ├── __init__.py
│   ├── test_operations.py     # Unit tests for operations
│   ├── test_integration.py   # Integration tests for API endpoints
│   └── test_e2e.py          # End-to-end tests with Playwright
├── .github/
│   └── workflows/
│       └── ci.yml          # GitHub Actions CI/CD pipeline
└── README.md              # Project documentation
```

## Installation and Setup

### Prerequisites

- Python 3.9 or higher
- pip (Python package installer)

### Local Development Setup

1. **Clone the repository**:
   ```bash
   git clone <your-repository-url>
   cd mod-8
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv calculator_env
   source calculator_env/bin/activate  # On Windows: calculator_env\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers** (for end-to-end tests):
   ```bash
   playwright install chromium
   ```

## Running the Application

### Start the Development Server

```bash
python main.py
```

Or using uvicorn directly:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The application will be available at:
- **Web Interface**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## API Endpoints

### Calculator Operations

All calculation endpoints accept POST requests with JSON payload:

```json
{
  "a": 10,
  "b": 5
}
```

**Available Endpoints**:

- `POST /add` - Addition
- `POST /subtract` - Subtraction  
- `POST /multiply` - Multiplication
- `POST /divide` - Division
- `POST /power` - Exponentiation
- `POST /modulo` - Modulo operation

**Response Format**:

```json
{
  "operation": "add",
  "operand_a": 10,
  "operand_b": 5,
  "result": 15,
  "timestamp": "2024-01-15T10:30:00.123456"
}
```

### Other Endpoints

- `GET /` - Web calculator interface
- `GET /health` - Health check endpoint

## Testing

The project includes comprehensive testing at three levels:

### Unit Tests

Test individual functions in isolation:

```bash
pytest tests/test_operations.py -v
```

### Integration Tests

Test API endpoints and FastAPI integration:

```bash
pytest tests/test_integration.py -v
```

### End-to-End Tests

Test complete user workflows using browser automation:

```bash
pytest tests/test_e2e.py -v
```

### Run All Tests

```bash
pytest -v
```

### Test Coverage

Generate test coverage report:

```bash
pip install coverage
coverage run -m pytest
coverage report -m
coverage html  # Generates HTML report in htmlcov/
```

## Logging

The application implements comprehensive logging:

- **Console Output**: Real-time logs during development
- **File Output**: Persistent logs in `calculator.log`
- **Log Levels**: INFO for operations, ERROR for exceptions
- **Log Format**: Timestamp, logger name, level, and message

Example log entries:

```
2024-01-15 10:30:00,123 - operations - INFO - Addition operation: 10 + 5 = 15
2024-01-15 10:30:05,456 - operations - ERROR - Division by zero attempted: 10 / 0
```

## Continuous Integration

The project uses GitHub Actions for automated testing and deployment:

### CI Pipeline Features

- **Multi-Python Version Testing**: Tests against Python 3.9, 3.10, and 3.11
- **Comprehensive Test Suite**: Unit, integration, and end-to-end tests
- **Code Quality Checks**: Linting with flake8
- **Security Scanning**: Safety and Bandit security checks
- **Coverage Reporting**: Test coverage analysis and reports
- **Build Artifacts**: Distribution packages and reports
- **Deployment**: Staging and production deployment workflows

### Workflow Triggers

- Push to `main` or `develop` branches
- Pull requests to `main` branch

## Development Guidelines

### Code Style

- Follow PEP 8 style guidelines
- Use type hints for function parameters and return values
- Write descriptive docstrings for all functions and classes
- Keep functions focused and single-purpose

### Testing Best Practices

- Write tests for all new functionality
- Maintain high test coverage (aim for >90%)
- Use descriptive test names that explain the scenario
- Test both happy paths and error conditions
- Mock external dependencies in unit tests

### Git Workflow

- Use descriptive commit messages
- Create feature branches for new development
- Use pull requests for code review
- Keep commits focused and atomic

## Error Handling

The application handles various error conditions:

- **Division by Zero**: Returns 400 error with descriptive message
- **Invalid Input**: FastAPI validates request format automatically
- **Server Errors**: Logged with full stack traces
- **Client Errors**: User-friendly error messages in web interface

## Performance Considerations

- **Async Support**: FastAPI provides async capabilities for scalability
- **Request Validation**: Pydantic models ensure data integrity
- **Error Boundaries**: Proper exception handling prevents crashes
- **Logging**: Structured logging for monitoring and debugging

## Future Enhancements

Potential improvements for future development:

1. **Database Integration**: Store calculation history persistently
2. **User Authentication**: User accounts and personal calculation history
3. **Advanced Operations**: Scientific calculator functions
4. **API Rate Limiting**: Prevent abuse of calculation endpoints
5. **Caching**: Redis caching for frequently accessed calculations
6. **Monitoring**: Application performance monitoring and alerting
7. **Documentation**: Interactive API documentation improvements

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For questions or issues:

1. Check the existing GitHub issues
2. Create a new issue with detailed description
3. Include steps to reproduce any bugs
4. Provide system information and error logs

## Acknowledgments

- FastAPI framework for excellent async web capabilities
- Playwright for reliable browser automation testing
- pytest for comprehensive testing framework
- GitHub Actions for seamless CI/CD integration
