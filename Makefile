.PHONY: help install run test lint migrate seed clean docker-build docker-up

help:
	@echo "Usage:"
	@echo "  make install     Install Python dependencies"
	@echo "  make run         Start Flask development server"
	@echo "  make test        Run test suite"
	@echo "  make lint        Run Ruff linter"
	@echo "  make migrate     Run database migrations"
	@echo "  make seed        Seed database with initial data"
	@echo "  make clean       Remove cache and build artifacts"
	@echo "  make docker-build  Build Docker images"
	@echo "  make docker-up   Start Docker Compose services"

install:
	cd backend && pip install -r requirements.txt

run:
	cd backend && flask run --host=0.0.0.0 --port=5000

test:
	cd backend && PYTHONPATH=. pytest tests/ -v

lint:
	cd backend && ruff check app/

migrate:
	cd backend && flask db upgrade

seed:
	cd backend && flask seed

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache
	rm -rf backend/.pytest_cache

docker-build:
	docker compose -f docker/docker-compose.yml build

docker-up:
	docker compose -f docker/docker-compose.yml up -d
