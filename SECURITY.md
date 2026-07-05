# Security Policy

## Reporting a Vulnerability

Report vulnerabilities to security@interviewiq.ai. We aim to respond within 48 hours.

## Best Practices

- All passwords hashed with bcrypt via `SecurityManager`
- JWT tokens signed with configurable secret
- CSRF protection enabled (except in test mode)
- File uploads restricted to allowed extensions
- Input validation on all API endpoints
- Rate limiting via middleware
- SQLAlchemy ORM prevents SQL injection
- Session management via Flask-Login
- HTTPS required in production
