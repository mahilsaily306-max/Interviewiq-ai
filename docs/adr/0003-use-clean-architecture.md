# ADR 0003: Use Clean Architecture with Feature Modules

**Status**: Accepted

## Context

As the application grows, a flat directory structure (`models/`, `services/`, `repositories/`, `routes/`) becomes difficult to navigate. Related code is scattered across directories. New developers struggle to understand domain boundaries.

## Decision

Organize code into **feature modules** under `modules/<domain>/`, each with its own models, schemas, repository, service, and routes. Cross-cutting concerns live in `shared/` and `core/`.

## Alternatives Considered

### Flat layer-based structure
- `models/`, `services/`, `repositories/`, `routes/` at the top level
- Simple but doesn't scale; a change to auth touches 4 directories

### Django-style apps
- Each app is a Django application with its own models/views/urls
- Close to what we chose but with tighter coupling to Django ORM

### Hexagonal Architecture (Ports & Adapters)
- More formal separation with explicit ports and adapters
- Overkill for current scope; would add significant boilerplate

## Rationale

1. **Cohesion**: All code for a feature lives in one directory
2. **Scalability**: Adding a new feature = adding a new module
3. **Developer experience**: Easy to find and modify related code
4. **Independence**: Modules can be developed, tested, and reasoned about in isolation
5. **Structure consistency**: Every module follows the same pattern (models → schemas → repository → service → routes)

## Consequences

- Shared utilities must live in `shared/` to avoid circular imports
- Modules may import from other modules' services (controlled dependency)
- Initial setup requires more files than a flat structure
