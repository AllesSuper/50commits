.PHONY: test lint clean install

install:
	pip install -r requirements.txt

test:
	pytest tests/

lint:
	ruff check src/ tests/
	black --check src/ tests/

format:
	black src/ tests/
	isort src/ tests/

clean:
	rm -rf .venv/ build/ dist/ *.egg-info/ counter.json

run:
	python -m src.main

run-debug:
	LOG_LEVEL=DEBUG python -m src.main --stats
