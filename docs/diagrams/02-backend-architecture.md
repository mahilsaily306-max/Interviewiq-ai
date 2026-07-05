# Backend Architecture

```mermaid
graph TD
    subgraph App["Flask Application"]
        Factory["App Factory<br/>(create_app)"]
        Config["Config<br/>Base / Dev / Prod / Test"]

        subgraph Modules["Feature Modules"]
            Auth["modules/auth<br/>User · Role · JWT"]
            Resume["modules/resume<br/>Upload · Parse · ATS"]
            Interview["modules/interview<br/>Questions · Answers"]
            Report["modules/report<br/>Reports · Analytics"]
        end

        subgraph Core["Core Layer"]
            DB["core/database.py<br/>SQLAlchemy + Alembic"]
            Security["core/security.py<br/>bcrypt + JWT"]
            Cache["core/cache.py<br/>Redis / Local"]
            Log["core/logging.py<br/>Request-aware"]
        end

        subgraph Shared["Shared Utilities"]
            BaseRepo["shared/database/<br/>BaseRepository"]
            Mixins["shared/mixins/<br/>Timestamp · SoftDelete · UUID"]
            Responses["shared/responses.py<br/>ok · created · error"]
            Pagination["shared/pagination.py<br/>Paginator"]
        end

        subgraph API["API Layer"]
            Middleware["api/middleware<br/>Auth · Rate Limit · Request ID"]
            Routes["api/routes<br/>auth · resume · interview · report · analytics · learning · health"]
        end

        subgraph Infrastructure["Infrastructure"]
            AI["infrastructure/ai<br/>Provider Factory"]
            Search["infrastructure/search<br/>SearchEngine"]
            Email["infrastructure/email<br/>EmailClient"]
        end
    end

    Factory --> Config
    Factory --> Core
    Factory --> Modules
    Factory --> API
    Factory --> Shared
    Factory --> Infrastructure
    Modules --> Shared
    Modules --> Core
    API --> Modules
    API --> Middleware
```
