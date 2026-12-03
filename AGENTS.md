# AGENTS.md

Guidance for AI coding agents (GitHub Copilot cloud agent, Copilot CLI, and others)
working in this repository. Detailed conventions live in `.github/copilot-instructions.md`
and `.github/instructions/`.

## Setup
```bash
uv sync
```

## Validate every change
```bash
uv run ruff check . && uv run ruff format --check . && uv run pytest -q
```

## Rules
- Parameterized SQL only – CodeQL and the security reviewer agent will block injections.
- Add or update tests for every behaviour change.
- Never commit secrets, `.env` or `*.db` files.
- Open small PRs that reference the issue they close (`Fixes #123`).
