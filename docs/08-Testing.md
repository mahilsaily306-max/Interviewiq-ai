# Testing

## Test Suite

Currently 8 tests covering core functionality. Tests are located in the `tests/` directory at the project root.

## Running Tests

```bash
# From project root
pytest tests/ -v

# With coverage
pytest tests/ -v --cov=backend/app --cov-report=term-missing

# Specific test file
pytest tests/test_auth.py -v
```

## Test Structure

```
tests/
├── conftest.py        # Fixtures: app, client, auth_headers
├── test_auth.py       # Registration and login (4 tests)
├── test_resume.py     # Resume upload (3 tests)
└── test_health.py     # Health endpoint (1 test)
```

## Fixtures

- **`app`** — Creates a Flask app in testing mode with an in-memory database
- **`client`** — Test client for HTTP requests
- **`auth_headers`** — Creates a user, logs in, returns `Authorization` header

## Writing Tests

- One test file per feature module
- Test both success and error paths
- Use descriptive test names (`test_register_duplicate_email`)
- Follow Arrange-Act-Assert pattern
- Use `auth_headers` fixture for authenticated endpoints

## CI Integration

Tests run automatically via GitHub Actions (`.github/workflows/tests.yml`) on every push and pull request to `main` and `develop` branches.
