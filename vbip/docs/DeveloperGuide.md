# Developer Guide

## Core Principles

1. **SOLID Principles**: Every class should have a single responsibility. Depend on abstractions (`app.core.interfaces`), not concretions.
2. **Never Hardcode**: Always use `app.core.settings`. Add new configs to `config.yaml` and `app/core/settings.py`.
3. **Handle Errors Gracefully**: Never let the app crash. Use custom exceptions from `app.core.exceptions`. Catch and log at the service boundary.
4. **No Criminal Labels**: The system assesses *observable behavioral risk*. Never use words like "thief", "steal", or "crime" in code, APIs, or logs.

## Adding a New Module

If you need to add a new AI capability (e.g., Facial Recognition):

1. **Define the Domain Model**: Create `app/models/domain/face.py`.
2. **Define the Interface**: Add `IFaceRecognizer` to `app/core/interfaces.py`.
3. **Implement the Module**: Create `app/faces/recognizer.py` implementing the interface.
4. **Create the Service**: Create `app/services/face_service.py` to handle orchestration and error logging.
5. **Register in DI**: Add it to `app/core/container.py` during the `wire()` phase.

## Code Style & Linting

We use Black, Ruff, and Mypy. Check your code before committing:

```bash
# Format code
black app/ tests/ scripts/

# Lint
ruff check app/ tests/ scripts/ --fix

# Type check
mypy app/
```

## Testing

Minimum required coverage is 90%.

```bash
# Run all tests
pytest

# Run only unit tests
pytest -m unit

# Run with coverage report
pytest --cov=app --cov-report=html
```
