# ADR 0001: Use Flask instead of FastAPI

**Status**: Accepted

## Context

InterviewIQ AI is an interview preparation platform that requires both server-rendered HTML pages and JSON API endpoints. The team evaluated Python web frameworks considering:

- Server-side rendering (SSR) with templates
- REST API support
- Authentication (session + JWT)
- ORM integration (SQLAlchemy)
- Deployment simplicity
- Ecosystem maturity

## Decision

Use **Flask** as the web framework.

## Alternatives Considered

### FastAPI
- **Pros**: Native async, auto-generated OpenAPI docs, Pydantic validation, faster for pure APIs
- **Cons**: Limited SSR support (Jinja2 is bolted on), smaller ecosystem for extensions, async complexities with SQLAlchemy

### Django
- **Pros**: Batteries-included, ORM, admin panel, mature
- **Cons**: Heavier, steeper learning curve, opinionated structure, overkill for this scope

## Rationale

1. **SSR-first**: Flask + Jinja2 provides natural server-rendered pages without a separate frontend
2. **Ecosystem**: Flask-Login, Flask-WTF, Flask-Migrate, Flask-CORS — all battle-tested
3. **Simplicity**: Minimal boilerplate, easy to understand and modify
4. **Deployment**: Runs on any WSGI server (gunicorn, waitress); Render, Heroku, Railway all support it natively
5. **SQLAlchemy**: Mature, well-documented integration with Flask-SQLAlchemy

## Consequences

- Async endpoints require additional setup (gevent, asyncio)
- API documentation must be maintained manually (or via Flasgger/APISpec)
