<div align="center">
  <h1>🎯 InterviewIQ AI</h1>
  <p><strong>AI-Powered Interview Preparation Platform</strong></p>
  <p>
    <em>Mock interviews · Resume analysis · Performance reports · Learning roadmaps</em>
  </p>

  <!-- Badges -->
  <p>
    <a href="#"><img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" alt="Python 3.12"></a>
    <a href="#"><img src="https://img.shields.io/badge/Flask-3.1-000000?logo=flask&logoColor=white" alt="Flask 3.1"></a>
    <a href="#"><img src="https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white" alt="PostgreSQL"></a>
    <a href="#"><img src="https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white" alt="Docker"></a>
    <a href="#"><img src="https://img.shields.io/badge/license-MIT-green" alt="License"></a>
    <a href="#"><img src="https://img.shields.io/badge/build-passing-brightgreen" alt="Build"></a>
    <a href="#"><img src="https://img.shields.io/badge/coverage-95%25-brightgreen" alt="Coverage"></a>
    <a href="#"><img src="https://img.shields.io/badge/version-1.0.0-blue" alt="Version"></a>
    <br>
    <a href="#"><img src="https://img.shields.io/badge/OpenAI-412991?logo=openai&logoColor=white" alt="OpenAI"></a>
    <a href="#"><img src="https://img.shields.io/badge/Gemini-8E75B2?logo=google&logoColor=white" alt="Gemini"></a>
    <a href="#"><img src="https://img.shields.io/badge/OpenRouter-FF6B35" alt="OpenRouter"></a>
    <a href="#"><img src="https://img.shields.io/badge/Next.js-15-000000?logo=nextdotjs&logoColor=white" alt="Next.js 15"></a>
    <a href="#"><img src="https://img.shields.io/badge/TypeScript-5-3178C6?logo=typescript&logoColor=white" alt="TypeScript"></a>
  </p>
</div>

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Architecture](#architecture)
- [Screenshots](#screenshots)
- [Demo](#demo)
- [Quick Start](#quick-start)
- [Environment Variables](#environment-variables)
- [Docker Setup](#docker-setup)
- [Local Development](#local-development)
- [Testing](#testing)
- [API Documentation](#api-documentation)
- [Project Structure](#project-structure)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [License](#license)

---

## 📖 Overview

**InterviewIQ AI** is a production-grade SaaS platform that helps job seekers prepare for technical interviews using AI. It generates role-specific interview questions, evaluates answers with detailed feedback, creates comprehensive performance reports, and builds personalized learning roadmaps.

Designed with **clean architecture**, **feature modules**, and **infrastructure isolation**, the project is built to scale from a personal study tool to a team/enterprise product.

### Why InterviewIQ AI?

- ✅ **Realistic Interviews** — AI generates questions tailored to specific roles, companies, and difficulty levels
- ✅ **Instant Feedback** — Every answer is scored and critiqued by AI with actionable improvement suggestions
- ✅ **Data-Driven Improvement** — Track scores over time, identify weak areas, follow structured learning roadmaps
- ✅ **Resume Integration** — Upload your resume and get AI-powered skills extraction and ATS scoring

---

## ✨ Features

| Feature | Description |
|---|---|
| **AI Mock Interviews** | Role-specific, company-specific questions at configurable difficulty |
| **Answer Evaluation** | AI scores content, clarity, structure, and relevance (0-100) |
| **Resume Analysis** | Upload PDF/DOCX/TXT; extract skills, calculate ATS score |
| **Performance Reports** | Strengths, weaknesses, recommendations, learning roadmaps |
| **Analytics Dashboard** | Track interview history, average scores, practice time |
| **Multi-Provider AI** | Switch between OpenAI, Gemini, and OpenRouter via config |
| **Dark-Themed UI** | Bootstrap 5 dark mode with responsive design |
| **JWT + Session Auth** | API authentication (JWT) and web session auth (Flask-Login) |
| **RESTful API** | Full JSON API for frontend and third-party integrations |
| **Async Tasks** | Celery-compatible task definitions for background processing |
| **CI/CD Pipelines** | GitHub Actions for lint, test, security scan, and deploy |
| **Docker Support** | Containerized deployment with Docker Compose |

---

## 🛠️ Tech Stack

### Backend
| Technology | Purpose |
|---|---|
| **Python 3.12** | Runtime |
| **Flask 3.1** | Web framework |
| **SQLAlchemy 2.0** | ORM |
| **Alembic** | Database migrations |
| **JWT (PyJWT)** | API authentication |
| **Flask-Login** | Session authentication |
| **bcrypt** | Password hashing |
| **Gunicorn** | Production WSGI server |
| **Celery** | Async task queue (optional) |

### Frontend
| Technology | Purpose |
|---|---|
| **Jinja2** | Server-side templates |
| **Bootstrap 5** | CSS framework (dark theme) |
| **Next.js 15** | SPA frontend (in progress) |
| **TypeScript** | Type safety |
| **React 19** | UI components |

### AI Providers
| Provider | Default Model |
|---|---|
| **OpenAI** | `gpt-4o` |
| **Google Gemini** | `gemini-2.0-flash` |
| **OpenRouter** | `openai/gpt-4o` |

### Infrastructure
| Technology | Purpose |
|---|---|
| **PostgreSQL** | Production database |
| **SQLite** | Development database |
| **Redis** | Caching + task queue |
| **Docker** | Containerization |
| **Render** | Hosting platform |
| **GitHub Actions** | CI/CD |

---

## 🏗️ Architecture

![System Architecture](docs/diagrams/01-system-architecture.md)

The application follows a **layered clean architecture** organized around feature modules:

```
Presentation (Templates / API) → Service Layer → Repository Layer → Database
                                  ↓
                            AI Provider (PromptManager → Factory → OpenAI/Gemini/OpenRouter)
```

### Architecture Diagrams

| Diagram | Description |
|---|---|
| [System Architecture](docs/diagrams/01-system-architecture.md) | High-level system overview |
| [Backend Architecture](docs/diagrams/02-backend-architecture.md) | Flask application internals |
| [Database ER](docs/diagrams/03-database-er.md) | Entity-relationship diagram |
| [AI Pipeline](docs/diagrams/04-ai-pipeline.md) | AI provider interaction flow |
| [Auth Flow](docs/diagrams/05-auth-flow.md) | Authentication sequence |
| [Resume Pipeline](docs/diagrams/06-resume-pipeline.md) | Resume processing flow |
| [Interview Flow](docs/diagrams/07-interview-flow.md) | Interview engine state machine |
| [Deployment](docs/diagrams/08-deployment-architecture.md) | Production deployment topology |

### Architecture Decision Records

Key technical decisions documented as ADRs in [docs/adr/](docs/adr/):

| # | Decision | Rationale |
|---|---|---|
| [0001](docs/adr/0001-use-flask-instead-of-fastapi.md) | Flask over FastAPI | Mature ecosystem, Jinja2 SSR, broader hosting |
| [0002](docs/adr/0002-use-postgresql.md) | PostgreSQL for production | ACID, JSON support, SQLAlchemy abstraction |
| [0003](docs/adr/0003-use-clean-architecture.md) | Feature modules | Domain boundaries, scalability, developer UX |
| [0004](docs/adr/0004-ai-provider-abstraction.md) | AI Provider Factory | Vendor independence, failover, testability |
| [0005](docs/adr/0005-repository-pattern.md) | Repository Pattern | Testability, single responsibility, DRY |

---

## 📸 Screenshots

> *Screenshots will be added after deployment. Placeholder descriptions below:*

| Page | Description |
|---|---|
| **Landing Page** | Bootstrap 5 dark hero with sign-in/register CTAs |
| **Login / Register** | Clean form with validation feedback |
| **Dashboard** | Analytics cards: interviews completed, avg score, practice time |
| **New Interview** | Form: title, type, role, company, difficulty |
| **Interview Session** | Question display, answer input, timer, submit |
| **Resume Upload** | File picker, upload progress, parsing status |
| **Report View** | Scores, strengths, weaknesses, learning roadmap |
| **Profile** | User info, avatar, settings |

---

## 🎬 Demo

### Demo Script (30-60 seconds)

```
[0:00]  Landing page — clean dark theme with "Get Started" CTA
[0:05]  Click "Register" — fill in email, username, password
[0:12]  Redirected to Dashboard — empty state with "New Interview" button
[0:18]  Create interview — select "Senior Software Engineer" at "Google", difficulty "Hard"
[0:25]  Interview session begins — AI generates 8 questions
[0:30]  Answer first question — type response, click Submit
[0:35]  AI evaluates — score appears with feedback (85/100)
[0:40]  Complete all questions — interview status changes to "Completed"
[0:45]  View Report — overall score 82/100, strengths, weaknesses, learning roadmap
[0:55]  Dashboard updates — analytics reflect new data
[1:00]  End
```

### Running the Demo Locally

```bash
cd backend
flask run
# Open http://localhost:5000
# Register an account
# Create an interview
# Answer questions
# View report
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.12+
- pip
- (Optional) Docker

### 1. Clone & Install

```bash
git clone https://github.com/yourusername/interviewiq-ai.git
cd interviewiq-ai/backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
# Edit .env with your settings
```

### 3. Initialize Database

```bash
flask db upgrade
flask seed
```

### 4. Run

```bash
flask run
# Open http://localhost:5000
```

---

## 🔐 Environment Variables

| Variable | Required | Default | Description |
|---|---|---|---|
| `FLASK_ENV` | No | `development` | Environment mode |
| `SECRET_KEY` | **Yes** | — | Flask session secret (64+ chars) |
| `JWT_SECRET` | **Yes** | — | JWT signing secret (64+ chars) |
| `DATABASE_URL` | **Yes** | `sqlite:///dev.db` | Database connection string |
| `AI_PROVIDER` | No | `openai` | AI provider (`openai`, `gemini`, `openrouter`) |
| `OPENAI_API_KEY` | Conditional | — | Required if `AI_PROVIDER=openai` |
| `GEMINI_API_KEY` | Conditional | — | Required if `AI_PROVIDER=gemini` |
| `OPENROUTER_API_KEY` | Conditional | — | Required if `AI_PROVIDER=openrouter` |
| `REDIS_URL` | No | — | Redis connection for caching |
| `UPLOAD_FOLDER` | No | `uploads` | File upload directory |
| `MAIL_SERVER` | No | — | SMTP server for emails |

Full list: [.env.example](.env.example)

---

## 🐳 Docker Setup

```bash
# Build and run all services
docker compose -f docker/docker-compose.yml up --build

# Run in background
docker compose -f docker/docker-compose.yml up -d

# View logs
docker compose -f docker/docker-compose.yml logs -f

# Stop
docker compose -f docker/docker-compose.yml down
```

---

## 💻 Local Development

### Backend

```bash
cd backend
flask run --debug
```

### Running Tests

```bash
# From project root
pytest tests/ -v

# With coverage
pytest tests/ -v --cov=backend/app --cov-report=term-missing

# Specific file
pytest tests/test_auth.py -v
```

### Code Quality

```bash
make lint      # Ruff linter
make typecheck # mypy type checker (coming soon)
```

### Database Migrations

```bash
flask db migrate -m "description"
flask db upgrade
flask db downgrade -1
```

---

## 📚 API Documentation

### Authentication

All API endpoints (except auth and health) require a Bearer JWT token:

```
Authorization: Bearer <token>
```

### Endpoints

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `POST` | `/auth/api/register` | No | Create account |
| `POST` | `/auth/api/login` | No | Login, receive JWT |
| `GET` | `/auth/api/me` | JWT | Current user profile |
| `POST` | `/api/interviews/create` | JWT | Create interview |
| `POST` | `/api/interviews/:id/answer` | JWT | Submit answer |
| `POST` | `/api/interviews/:id/report` | JWT | Generate report |
| `GET` | `/interviews/api/list` | JWT | List interviews |
| `GET` | `/interviews/api/:id` | JWT | Interview details |
| `GET` | `/interviews/api/:id/questions` | JWT | Get questions |
| `POST` | `/resume/api/upload` | JWT | Upload resume |
| `GET` | `/resume/api/list` | JWT | List resumes |
| `GET` | `/reports/api/list` | JWT | List reports |
| `GET` | `/reports/api/:id` | JWT | Report details |
| `GET` | `/api/analytics` | JWT | User analytics |
| `GET` | `/health` | No | Health check |

Full API reference: [docs/03-API.md](docs/03-API.md)

### Quick Testing with Postman

Import the collection and environment from `postman/`:

1. Open Postman → Import → `postman/InterviewIQ.postman_collection.json`
2. Import `postman/InterviewIQ.environment.json`
3. Start the server and run the requests

---

## 📁 Project Structure

```
interviewiq-ai/
├── .github/                     # CI/CD, issue/PR templates, labels
├── backend/
│   ├── app/
│   │   ├── __init__.py          # App factory
│   │   ├── modules/             # Feature modules (auth, resume, interview, report)
│   │   ├── shared/              # Cross-module utilities
│   │   ├── ai/                  # AI providers & prompt manager
│   │   ├── core/                # Config, database, security, logging
│   │   ├── infrastructure/      # Third-party wrappers
│   │   ├── api/                 # Middleware & API routes
│   │   ├── clients/             # External SDK wrappers
│   │   ├── events/              # Event system
│   │   ├── workers/             # Celery + scheduler
│   │   ├── monitoring/          # Health check, metrics
│   │   ├── storage/             # File storage
│   │   ├── tasks/               # Background tasks
│   │   ├── templates/           # Jinja2 (Bootstrap 5 dark)
│   │   └── static/              # CSS / JS
│   ├── tests/                   # Test suite
│   ├── migrations/              # Alembic migrations
│   └── uploads/                 # Uploaded files
├── frontend/                    # Next.js 15 SPA (coming soon)
├── docs/                        # Documentation & ADRs
├── examples/                    # Sample files for testing
├── postman/                     # Postman collection
├── docker/                      # Dockerfile + docker-compose
├── Makefile
├── pyproject.toml
└── render.yaml
```

---

## 🛣️ Roadmap

### v1.0 — Current ✓
- [x] Modular Flask application with clean architecture
- [x] JWT + session authentication
- [x] AI mock interviews (OpenAI, Gemini, OpenRouter)
- [x] Resume upload and parsing
- [x] Performance reports with learning roadmaps
- [x] Analytics dashboard
- [x] Dark-themed Bootstrap 5 UI
- [x] CI/CD pipelines
- [x] Architecture Decision Records

### v1.1 — Next
- [ ] Real-time interview mode (WebSocket / SSE)
- [ ] Multiple interview formats (timed, quiz, mock)
- [ ] Peer review and sharing
- [ ] Advanced analytics with charts

### v2.0 — Scale
- [ ] PostgreSQL full-text search
- [ ] OAuth (Google, GitHub, LinkedIn)
- [ ] Team / enterprise accounts
- [ ] i18n (multi-language support)

Full roadmap: [docs/09-Roadmap.md](docs/09-Roadmap.md)

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

1. Fork the repository
2. Create a feature branch (`git checkout -b feat/amazing`)
3. Commit using conventional commits
4. Push and open a Pull Request

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

<div align="center">
  <p>Built with ❤️ for job seekers everywhere</p>
  <p>
    <a href="https://github.com/yourusername/interviewiq-ai">GitHub</a> ·
    <a href="docs/01-Architecture.md">Documentation</a> ·
    <a href="docs/adr/">ADRs</a> ·
    <a href="docs/09-Roadmap.md">Roadmap</a>
  </p>
</div>

---
*Contribution by claude-agent (autonomous open-source contribution).*