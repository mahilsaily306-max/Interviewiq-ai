# ADR 0005: Repository Pattern for Data Access

**Status**: Accepted

## Context

Data access logic is interspersed with business logic in many applications, making it difficult to:
- Test services without a database
- Change database vendors or schemas
- Reason about query complexity separately from business rules

## Decision

Use the **Repository Pattern** to isolate data access logic in dedicated repository classes. Each feature module has its own repository that encapsulates all database queries for that domain.

## Alternatives Considered

### Direct SQLAlchemy queries in services
- Simple but tightly couples business logic to ORM specifics
- Impossible to unit test services without a database

### Active Record (SQLAlchemy model methods)
- Queries live on model classes
- Violates Single Responsibility Principle (models handle both data and persistence)

### Generic CRUD with overrides
- A `BaseRepository` with common methods, specialized by each module
- Chosen approach: balances reuse with flexibility

## Rationale

1. **Testability**: Services can be tested with mock repositories
2. **Single responsibility**: Services handle business logic, repositories handle data access
3. **Query isolation**: Complex queries are contained and documented in one place
4. **DRY via BaseRepository**: Common operations (get_by_id, create, paginate) are inherited
5. **Consistent API**: Every module exposes the same data access patterns

## Consequences

- More files to maintain (one repository per module)
- Simple queries may feel like over-engineering
- Transaction management must be handled at the service layer (not in repositories)
