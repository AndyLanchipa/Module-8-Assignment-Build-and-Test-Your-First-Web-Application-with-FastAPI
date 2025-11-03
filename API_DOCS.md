# API Documentation

## FastAPI Calculator REST API

This document provides detailed information about the Calculator REST API endpoints.

### Base URL
```
http://localhost:8000
```

### Authentication
No authentication is required for this API.

## Endpoints

### Health Check
Check the health status of the API.

**GET** `/health`

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:00.123456"
}
```

### Calculator Operations

All calculator operations follow the same request/response pattern:

**Request Body:**
```json
{
  "a": 10.5,
  "b": 5.2
}
```

**Response:**
```json
{
  "operation": "add",
  "operand_a": 10.5,
  "operand_b": 5.2,
  "result": 15.7,
  "timestamp": "2024-01-15T10:30:00.123456"
}
```

#### Addition
**POST** `/add`

Adds two numbers together.

**Example:**
```bash
curl -X POST "http://localhost:8000/add" \
     -H "Content-Type: application/json" \
     -d '{"a": 10, "b": 5}'
```

#### Subtraction
**POST** `/subtract`

Subtracts the second number from the first number.

**Example:**
```bash
curl -X POST "http://localhost:8000/subtract" \
     -H "Content-Type: application/json" \
     -d '{"a": 10, "b": 3}'
```

#### Multiplication
**POST** `/multiply`

Multiplies two numbers.

**Example:**
```bash
curl -X POST "http://localhost:8000/multiply" \
     -H "Content-Type: application/json" \
     -d '{"a": 4, "b": 7}'
```

#### Division
**POST** `/divide`

Divides the first number by the second number.

**Example:**
```bash
curl -X POST "http://localhost:8000/divide" \
     -H "Content-Type: application/json" \
     -d '{"a": 20, "b": 4}'
```

**Error Response (Division by Zero):**
```json
{
  "detail": "Cannot divide by zero"
}
```

#### Power
**POST** `/power`

Raises the first number to the power of the second number.

**Example:**
```bash
curl -X POST "http://localhost:8000/power" \
     -H "Content-Type: application/json" \
     -d '{"a": 2, "b": 3}'
```

#### Modulo
**POST** `/modulo`

Returns the remainder when the first number is divided by the second number.

**Example:**
```bash
curl -X POST "http://localhost:8000/modulo" \
     -H "Content-Type: application/json" \
     -d '{"a": 17, "b": 5}'
```

**Error Response (Modulo by Zero):**
```json
{
  "detail": "Cannot perform modulo with zero divisor"
}
```

## Error Handling

The API returns appropriate HTTP status codes:

- **200 OK**: Successful calculation
- **400 Bad Request**: Invalid operation (e.g., division by zero)
- **422 Unprocessable Entity**: Invalid request format

## Rate Limiting

Currently, no rate limiting is implemented. For production use, consider implementing rate limiting to prevent abuse.

## Interactive Documentation

FastAPI automatically generates interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Testing the API

### Using curl

```bash
# Test addition
curl -X POST "http://localhost:8000/add" \
     -H "Content-Type: application/json" \
     -d '{"a": 15, "b": 25}'

# Test division with error
curl -X POST "http://localhost:8000/divide" \
     -H "Content-Type: application/json" \
     -d '{"a": 10, "b": 0}'
```

### Using Python requests

```python
import requests

# Test addition
response = requests.post(
    "http://localhost:8000/add",
    json={"a": 10, "b": 5}
)
print(response.json())

# Test health check
health = requests.get("http://localhost:8000/health")
print(health.json())
```

### Using JavaScript fetch

```javascript
// Test multiplication
fetch('http://localhost:8000/multiply', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
    },
    body: JSON.stringify({a: 6, b: 7})
})
.then(response => response.json())
.then(data => console.log(data));
```

## Support

For issues or questions about the API, please create an issue in the project repository.
