# Architectural Decisions

This document summarizes the key architectural decisions made during the development of InterviewIQ AI. Each decision is documented in detail as an Architecture Decision Record (ADR) in `docs/adr/`.

## Decision Summary

| # | Decision | Rationale |
|---|---|---|
| 0001 | Flask over FastAPI | Mature ecosystem, Jinja2 templating for SSR, broader hosting options |
| 0002 | PostgreSQL/SQLite | SQLite for dev simplicity, PostgreSQL for production reliability |
| 0003 | Clean architecture with feature modules | Domain boundaries align with directory structure, scales with team size |
| 0004 | AI provider abstraction via factory | Swap providers via env var, no code changes, future-proof |
| 0005 | Repository pattern | Isolates data access, simplifies testing with mock repositories |

## Key Principles

1. **Module independence** — Each feature module can be developed, tested, and deployed independently
2. **Infrastructure isolation** — External services behind abstractions; swap implementations without touching business logic
3. **Single AI entry point** — PromptManager routes all AI calls through a unified interface
4. **Configuration over code** — Environment-driven config via dataclass; no hardcoded values
5. **Testability** — Repository pattern + dependency injection makes unit testing straightforward

## ADR Index

| ADR | Title | Status |
|---|---|---|
| [0001](adr/0001-use-flask-instead-of-fastapi.md) | Use Flask instead of FastAPI | Accepted |
| [0002](adr/0002-use-postgresql.md) | Use PostgreSQL for production | Accepted |
| [0003](adr/0003-use-clean-architecture.md) | Use Clean Architecture with Feature Modules | Accepted |
| [0004](adr/0004-ai-provider-abstraction.md) | AI Provider Abstraction via Factory Pattern | Accepted |
| [0005](adr/0005-repository-pattern.md) | Repository Pattern for Data Access | Accepted |
