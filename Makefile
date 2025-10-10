# urlops Makefile
# Minimal commands for development and testing

.PHONY: help test test-coverage clean install dev-install lint format format-check

# Default target
help:
	@echo "Available commands:"
	@echo "  test         - Run all tests"
	@echo "  test-coverage - Run tests with coverage report"
	@echo "  install      - Install package in development mode"
	@echo "  dev-install  - Install development dependencies"
	@echo "  lint         - Run linting checks"
	@echo "  format       - Format code with black"
	@echo "  format-check - Check code formatting"
	@echo "  clean        - Clean up build artifacts"
	@echo "  help         - Show this help message"

# Run tests
test:
	python tests/run_tests.py

# Run tests with coverage
test-coverage:
	pytest tests/ --cov=urlops --cov-report=term-missing --cov-report=xml

# Install package in development mode
install:
	pip install -e .

# Install development dependencies
dev-install:
	pip install -e ".[dev]"

# Run linting
lint:
	ruff check urlops/ tests/

# Format code
format:
	black urlops/ tests/

# Check code formatting
format-check:
	black --check urlops/ tests/


# Clean build artifacts
clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
