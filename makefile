# Makefile for Multivariable Function Analyzer

PYTHON := python
PIP := pip

install:
	$(PIP) install -r requirements.txt

test:
	pytest -v backend/test_math_utils.py

run:
	uvicorn backend.main:app --reload

# Serve frontend and backend together
dev:
	# Start backend in background
	uvicorn backend.main:app --reload --port 8000 &
	# Serve frontend on a different port
	cd frontend && python -m http.server 5500

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete