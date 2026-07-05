# Security

## Reporting Vulnerabilities

Report security issues to **security@interviewiq.ai**. We aim to respond within 48 hours.

## Authentication

- **Password Hashing**: bcrypt via `werkzeug.security` / `SecurityManager`
- **Session Auth**: Flask-Login with cookie-based sessions
- **API Auth**: JWT (HS256) with configurable expiry (default 7 days)
- **Token Storage**: JWT sent via `Authorization: Bearer` header

## Data Protection

- **CSRF**: Enabled on all web forms via Flask-WTF (disabled in test mode)
- **SQL Injection**: Prevented by SQLAlchemy ORM (parameterized queries)
- **File Uploads**: Restricted to `.pdf`, `.docx`, `.txt`; size limited to 10MB
- **Input Validation**: All API inputs validated before processing

## Infrastructure

- **Secrets**: Managed via environment variables, never hardcoded
- **CORS**: Configurable via `CORS_ORIGINS` setting
- **Rate Limiting**: Configurable per-endpoint limits via middleware
- **HTTPS**: Required in production (enforced by Render platform)
- **Request ID**: Every request tagged for traceability

## Production Checklist

- [ ] Set strong `SECRET_KEY` and `JWT_SECRET` (32+ chars, cryptographically random)
- [ ] Enable HTTPS
- [ ] Configure PostgreSQL (not SQLite)
- [ ] Set restrictive `CORS_ORIGINS`
- [ ] Enable rate limiting
- [ ] Rotate secrets regularly
- [ ] Monitor failed login attempts
