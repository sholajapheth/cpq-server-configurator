# CPQ Server Configurator - Backend Makefile

.PHONY: help install run dev test lint clean format docs

# Default target
help:
	@echo "CPQ Server Configurator - Backend Commands"
	@echo "=========================================="
	@echo "install    - Install dependencies"
	@echo "run        - Run the FastAPI server"
	@echo "dev        - Run in development mode with auto-reload"
	@echo "test       - Run tests"
	@echo "lint       - Run linting checks"
	@echo "format     - Format code with black"
	@echo "clean      - Clean up cache and temporary files"
	@echo "docs       - Generate API documentation"
	@echo "build      - Build the application"
	@echo "docker     - Build and run with Docker"

# Install dependencies
install:
	@echo "Installing dependencies..."
	poetry install

# Run the FastAPI server
run:
	@echo "Starting FastAPI server..."
	poetry run uvicorn app.main:app --host 0.0.0.0 --port 8000

# Run in development mode with auto-reload
dev:
	@echo "Starting FastAPI server in development mode..."
	poetry run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# Run tests
test:
	@echo "Running tests..."
	poetry run pytest tests/ -v

# Run linting checks
lint:
	@echo "Running linting checks..."
	poetry run flake8 app/ tests/
	poetry run black --check app/ tests/
	poetry run mypy app/

# Format code with black
format:
	@echo "Formatting code..."
	poetry run black app/ tests/

# Clean up cache and temporary files
clean:
	@echo "Cleaning up..."
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/

# Generate API documentation
docs:
	@echo "Generating API documentation..."
	@echo "API documentation available at: http://localhost:8000/docs"
	@echo "ReDoc available at: http://localhost:8000/redoc"

# Build the application
build:
	@echo "Building application..."
	poetry run python -m py_compile app/main.py

# Docker commands
docker-build:
	@echo "Building Docker image..."
	docker build -t cpq-backend .

docker-run:
	@echo "Running Docker container..."
	docker run -p 8000:8000 cpq-backend

docker-clean:
	@echo "Cleaning Docker images..."
	docker rmi cpq-backend || true

# Setup development environment
setup: install
	@echo "Setting up development environment..."
	pre-commit install

# Check application health
health:
	@echo "Checking application health..."
	curl -f http://localhost:8000/health || echo "Server not running"

# Show logs
logs:
	@echo "Showing application logs..."
	tail -f logs/app.log
