.PHONY: install lint test run up down

install:
	pip install -r requirements.txt -r requirements-dev.txt

lint:
	ruff check .

test:
	pytest -q

run:
	streamlit run src/main.py

up:
	docker compose up --build

down:
	docker compose down
