# Architecture

## Overview

InterviewIQ AI follows a **layered clean architecture** organized around feature modules. Each domain (auth, resume, interview, report) is self-contained with its own models, schemas, repository, service, and routes.

```
┌──────────────────────────────┐
│   Presentation Layer         │  Jinja2 templates, API routes, middleware
│   (modules/*/routes.py)      │
├──────────────────────────────┤
│   Service Layer              │  Business logic & orchestration
│   (modules/*/service.py)     │
├──────────────────────────────┤
│   Repository Layer           │  Data access & query logic
│   (modules/*/repository.py)  │
├──────────────────────────────┤
│   Domain Layer               │  SQLAlchemy ORM models
│   (modules/*/models.py)      │
└──────────────────────────────┘
```

## Package Layout

```
backend/app/
├── modules/           # Feature modules (auth, resume, interview, report)
│   └── <name>/
│       ├── models.py         # SQLAlchemy ORM models
│       ├── schemas.py        # Dataclass DTOs
│       ├── repository.py     # Data access layer
│       ├── service.py        # Business logic
│       └── routes.py         # Flask blueprints (web + API)
├── shared/            # Cross-module utilities
│   ├── database/      #   BaseRepository (generic CRUD)
│   ├── schemas/       #   Schema helpers (as_dict, from_dict)
│   ├── mixins/        #   TimestampMixin, SoftDeleteMixin, UUIDMixin
│   ├── pagination.py  #   Paginator + Page dataclass
│   ├── permissions.py #   Admin/owner decorators
│   ├── responses.py   #   ok(), created(), error() response helpers
│   ├── types.py       #   AppConfig, AIResponse, FileInfo
│   └── utils.py       #   generate_uuid, secure_filename, extract_text
├── ai/                # AI providers & prompt manager
│   ├── providers/     #   OpenAI, Gemini, OpenRouter implementations
│   ├── prompts/       #   Structured prompt templates
│   ├── prompt_manager.py  # Central AI orchestration
│   ├── evaluator.py   #   Answer evaluation
│   ├── parser.py      #   Resume parsing
│   └── embeddings.py  #   Text embeddings
├── core/              # Application core
│   ├── config/        #   Base, development, production, testing configs
│   │   ├── base.py
│   │   ├── development.py
│   │   ├── production.py
│   │   ├── testing.py
│   │   └── settings.py
│   ├── database.py    #   SQLAlchemy init
│   ├── security.py    #   bcrypt hashing + JWT
│   ├── logging.py     #   Request-aware logging
│   ├── cache.py       #   Redis/local cache abstraction
│   ├── error_handler.py   # 403/404/500 handlers
│   └── context_processors.py  # Template globals
├── infrastructure/    # Third-party wrappers
│   ├── ai/            #   Re-exports from app.ai
│   ├── cache/         #   Re-exports from app.core.cache
│   ├── database/      #   Re-exports from app.core.database
│   ├── email/         #   Re-exports from app.clients.email
│   ├── logging/       #   Re-exports from app.core.logging
│   ├── search/        #   SearchEngine abstraction
│   └── storage/       #   Re-exports from app.storage
├── api/               # API layer
│   ├── middleware/    #   JWT auth, rate limiting, request ID, logging
│   └── routes/        #   Main dashboard, health, analytics endpoints
├── clients/           # External SDK wrappers (OpenAI, Gemini, Email, Redis)
├── events/            # Event system (dispatch/on pattern)
├── workers/           # Celery config + scheduler
├── monitoring/        # Health check, metrics, tracing
├── storage/           # File storage (local, S3)
├── tasks/             # Async task definitions
├── templates/         # Jinja2 templates (Bootstrap 5 dark theme)
└── static/            # CSS, JS, images
```

## Request Flow

```
HTTP Request
    │
    ▼
Middleware (Request ID → Logging → Rate Limit → JWT Auth)
    │
    ▼
Route Handler (modules/*/routes.py)
    │
    ▼
Service Layer (modules/*/service.py)
    │
    ▼
Repository Layer (modules/*/repository.py) ──► DB
    │
    ▼
AI Provider (PromptManager → Factory → Provider)
```

## Design Principles

1. **Separation of concerns** — Each layer has a single responsibility
2. **Feature modules** — Domain boundaries align with directory structure
3. **Dependency inversion** — Services depend on abstractions (interfaces)
4. **Repository pattern** — Data access isolated behind repositories
5. **DTOs via schemas** — Dataclass-based request/response objects
6. **Single AI entry point** — PromptManager centralizes all AI orchestration
7. **Provider factory** — AI provider selected via env var, no code changes
8. **Infrastructure isolation** — External services wrapped behind abstractions
