## Automated API Testing

The application is tested using Pytest and FastAPI TestClient.

### Test Coverage

- Total automated tests: 16
- Passed: 16
- Failed: 0
- Application code coverage: 100%

### Testing Scenarios

- Health endpoint validation
- Chat API functional testing
- Supported and unsupported questions
- Request payload validation
- Empty and missing input validation
- Minimum and maximum input length boundaries
- Invalid data types
- HTTP status code and response structure validation

### Run Tests

```bash
pytest -v
```

### Generate Coverage Report

```bash
pytest --cov=app --cov-report=term-missing
```

### Generate HTML Coverage Report

```bash
pytest --cov=app --cov-report=html
open htmlcov/index.html
```
