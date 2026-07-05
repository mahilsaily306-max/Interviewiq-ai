# ADR 0002: Use PostgreSQL for production

**Status**: Accepted

## Context

The application requires a relational database for user accounts, resumes, interviews, answers, and reports. The choice affects development workflow, hosting costs, and query capabilities.

## Decision

Use **SQLite** for development/testing and **PostgreSQL** for production.

## Alternatives Considered

### SQLite everywhere
- **Pros**: Zero configuration, file-based, no server process
- **Cons**: No concurrent writes, limited ALTER TABLE, no user management, unsuitable for production

### MySQL / MariaDB
- **Pros**: Widely hosted, good performance
- **Cons**: Slightly different SQL dialect, less JSON support than PostgreSQL

### MongoDB
- **Pros**: Schema-less, flexible documents
- **Cons**: No joins, no ACID transactions across collections, weaker ecosystem with SQLAlchemy

## Rationale

1. **SQLite for dev**: Zero setup, fast iteration, easy test database reset
2. **PostgreSQL for prod**: Full ACID compliance, excellent JSON support, concurrent connections, rich extension ecosystem (pgvector for embeddings)
3. **SQLAlchemy abstraction**: ORM hides database differences; switching requires only `DATABASE_URL` change
4. **Hosting**: Render, Railway, Heroku all provide managed PostgreSQL at low cost

## Consequences

- Must avoid SQLite-specific features that don't exist in PostgreSQL
- Migration scripts needed for schema changes (handled by Alembic)
- Production deployments require a PostgreSQL instance
