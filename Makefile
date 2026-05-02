.PHONY: install test lint run up down

install:
	python -m pip install -e '.[dev]'

test:
	pytest -q

lint:
	ruff check .

run:
	uvicorn services.gateway.src.main:app --reload --host 0.0.0.0 --port 8000

up:
	docker compose -f infra/docker-compose.yml up -d

down:
	docker compose -f infra/docker-compose.yml down
