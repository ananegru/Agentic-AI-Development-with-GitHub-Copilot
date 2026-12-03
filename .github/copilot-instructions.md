# ParcelPilot – instructions for GitHub Copilot

ParcelPilot is DutchFreight's parcel tracking service: a FastAPI JSON API plus a small
vanilla HTML/JS web UI, backed by SQLite (standard library `sqlite3`).

## Project layout
- `app/main.py` – FastAPI app and routes (`/health`, `/api/parcels/...`, `/` serves the UI)
- `app/db.py` – schema, connection handling, seed data
- `app/models.py` – Pydantic request/response models
- `app/static/` – web UI (`index.html`, `app.js`, `styles.css`), no build step
- `tests/` – pytest suite using FastAPI's `TestClient` and a temp SQLite DB per test

## How to build, test and validate
Dependencies are managed with [uv](https://docs.astral.sh/uv/). Always run these before
finishing a change – CI runs the same commands and they must pass:

```bash
uv sync                       # install dependencies
uv run ruff check .           # lint (includes bandit security rules "S")
uv run ruff format --check .  # formatting
uv run pytest -q              # tests
uv run uvicorn app.main:app --reload   # run locally on http://127.0.0.1:8000
```

## Conventions
- Python 3.12+, type hints everywhere, Pydantic v2 models for all request/response bodies.
- **Always use parameterized SQL** (`?` placeholders). Never build SQL with f-strings,
  `%` or `+` concatenation – this is a hard security requirement.
- Tracking IDs look like `DF123456789NL`.
- Every new endpoint or behaviour change needs a pytest test in `tests/`.
- Keep the UI dependency-free; use `textContent` (never `innerHTML`) for user data.
- Do not commit secrets, `.env` files or `*.db` files.
- Keep pull requests small and focused; reference the issue they close.
