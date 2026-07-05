# Contributing

## Getting Started

1. Fork the repository
2. Create a feature branch: `git checkout -b feat/description`
3. Install dependencies: `pip install -r requirements.txt`
4. Run tests: `pytest tests/ -v`
5. Commit using conventional commits
6. Push and open a pull request

## Development Setup

```bash
git clone https://github.com/yourusername/interviewiq-ai.git
cd interviewiq-ai/backend
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
cp .env.example .env
flask seed
flask run
```

## Code Style

- **Formatter**: Ruff (default rules)
- **Types**: Type hints on all function signatures
- **Naming**: `snake_case` for functions/vars, `PascalCase` for classes
- **Imports**: stdlib → third-party → local (absolute imports)
- **Line length**: 120 characters

## Module Structure

Every feature module follows the same layout:

```
modules/<name>/
├── __init__.py      # Re-exports
├── models.py        # SQLAlchemy models
├── schemas.py       # Dataclass DTOs
├── repository.py    # Data access
├── service.py       # Business logic
└── routes.py        # Flask blueprints
```

## Pull Request Guidelines

- Keep PRs focused on a single concern
- Write tests for new functionality
- Update documentation when changing behavior
- Use conventional commit messages: `feat:`, `fix:`, `docs:`, `refactor:`, `test:`
- Ensure all tests pass before requesting review

## Code of Conduct

See [CODE_OF_CONDUCT.md](../CODE_OF_CONDUCT.md).
