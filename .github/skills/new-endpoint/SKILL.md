---
name: new-endpoint
description: Scaffold a new ParcelPilot API endpoint with Pydantic models, a thin route, business logic in a pure function, and tests. Use when asked to add or change an API endpoint.
---

# Add a ParcelPilot API endpoint

Follow the repository conventions in `.github/copilot-instructions.md` and
`.github/instructions/python-api.instructions.md`.

1. Add request/response Pydantic models to `app/models.py` (use `Field` constraints for validation).
2. Put business logic in a pure, unit-testable function in its own module under `app/`.
3. Add the route in `app/main.py`, injecting the database with the `Db` dependency.
   SQL must use `?` placeholders – never f-strings or concatenation.
4. Add unit tests for the logic and API tests using the `client` fixture in `tests/`.
5. Validate: `uv run ruff check . && uv run ruff format . && uv run pytest -q` – fix any failures.
6. If the UI should show the new data, update `app/static/` using `textContent`, never `innerHTML`.
7. Summarise the change and propose a PR title that references the issue (`Fixes #N`).
