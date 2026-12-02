.DEFAULT_GOAL := help
.PHONY: help sync format lint typecheck test check-deps lock-check check clean

help: ## Show available commands
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*## "}; {printf "  %-12s %s\n", $$1, $$2}'

sync: ## Install all apps and dev tools into .venv
	uv sync --all-packages

format: ## Format code and apply safe lint fixes
	uv run ruff format
	uv run ruff check --fix

lint: ## Check formatting and lint rules (no changes)
	uv run ruff format --check
	uv run ruff check

typecheck: ## Type-check all apps with mypy
	uv run --all-packages mypy apps/*/src

test: ## Run tests
	uv run --all-packages pytest

check-deps: ## Check every app declares the packages it imports
	for app in apps/*/; do (cd "$$app" && uv run deptry src) || exit 1; done

lock-check: ## Fail if uv.lock is out of date
	uv lock --check

check: lint typecheck check-deps lock-check ## Run all checks (before committing)

clean: ## Remove caches
	find . -type d \( -name __pycache__ -o -name .mypy_cache -o -name .ruff_cache -o -name .pytest_cache \) -not -path './.venv/*' -prune -exec rm -rf {} +
