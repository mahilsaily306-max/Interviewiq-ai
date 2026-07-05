# Deployment

## Render (Recommended)

1. Connect your GitHub repository to Render
2. Use the provided `render.yaml` for infrastructure-as-code
3. Set environment variables in the Render dashboard:

```
FLASK_ENV=production
SECRET_KEY=<64-char-random>
JWT_SECRET=<64-char-random>
DATABASE_URL=<Render PostgreSQL URL>
AI_PROVIDER=openai
OPENAI_API_KEY=<your-key>
```

4. Render automatically runs `gunicorn app:create_app()`

## Docker

```bash
# Build and run
docker compose -f docker/docker-compose.yml up --build
```

## Manual

```bash
cd backend
pip install -r requirements.txt
flask db upgrade
flask seed
gunicorn -w 4 -b 0.0.0.0:8000 "app:create_app()"
```

## CI/CD

GitHub Actions workflows are in `.github/workflows/`:

- `tests.yml` — Run pytest on push/PR
- `backend.yml` — Ruff lint + mypy typecheck
- `deploy.yml` — Deploy to Render on push to main

## Production Checklist

- [ ] Strong `SECRET_KEY` and `JWT_SECRET`
- [ ] HTTPS enabled
- [ ] PostgreSQL (not SQLite)
- [ ] Redis for caching and task queue
- [ ] Restrictive CORS origins
- [ ] Rate limiting enabled
- [ ] Logging and monitoring configured
- [ ] Database migrations applied
- [ ] Admin user seeded
- [ ] Regular secret rotation
