.PHONY: help install install-dev app test lint fmt typecheck db-shell clean

help:
	@echo "install      install runtime dependencies"
	@echo "install-dev  install runtime + dev dependencies"
	@echo "app          run the Streamlit app on :8501"
	@echo "test         run the test suite"
	@echo "lint / fmt   ruff check / ruff format"
	@echo "typecheck    mypy over nirvaan/"
	@echo "db-shell     open db/nirvaan.db in sqlite3"
	@echo "clean        remove caches"

install:
	python3 -m pip install --no-cache-dir -r requirements.txt
	@touch .deps-installed

install-dev:
	python3 -m pip install --no-cache-dir -r requirements-dev.txt
	@touch .deps-installed

app:
	streamlit run app.py

test:
	python3 -m pytest

lint:
	ruff check .

fmt:
	ruff format .

typecheck:
	mypy nirvaan

db-shell:
	sqlite3 $${NIRVAAN_DB_PATH:-db/nirvaan.db}

clean:
	rm -rf .pytest_cache .ruff_cache .mypy_cache
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
