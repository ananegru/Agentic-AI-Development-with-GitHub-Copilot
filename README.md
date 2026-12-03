# 📦 ParcelPilot — Agentic AI Development with GitHub Copilot

ParcelPilot is a small parcel-tracking service for **DutchFreight**, a fictional Dutch
logistics scale-up. It's a realistic but compact codebase (FastAPI + SQLite + a vanilla
web UI) used to demonstrate the full **agentic software development lifecycle on GitHub**.

> **Agents do the work. GitHub keeps it safe.**

| Stage | What's shown | Where in this repo |
| --- | --- | --- |
| **Plan** | Well-written issues with acceptance criteria become the prompt | [Issues](../../issues), [`ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE) |
| **Delegate** | Assign issues to **Copilot cloud agent** → draft PRs in the background | [`copilot-setup-steps.yml`](.github/workflows/copilot-setup-steps.yml) |
| **Build** | **Agent mode** in VS Code, **Copilot CLI** in the terminal, the **GitHub Copilot app**, MCP tools | [`.vscode/mcp.json`](.vscode/mcp.json) |
| **Steer** | Repo-wide & path-specific instructions, `AGENTS.md`, a custom agent, a prompt file, a skill | [`.github/`](.github) |
| **Review** | **Copilot code review** + human review on every PR | [PR template](.github/pull_request_template.md) |
| **Secure** | **CodeQL + Copilot Autofix**, secret scanning & push protection, Dependabot, dependency review | [`SECURITY.md`](SECURITY.md) |
| **Govern** | Rulesets on `main`: PRs required, CI + code scanning must pass | Settings → Rules |

## Copilot customization in this repo

| File | Purpose |
| --- | --- |
| [`.github/copilot-instructions.md`](.github/copilot-instructions.md) | Repository-wide context: layout, build/test commands, conventions |
| [`.github/instructions/*.instructions.md`](.github/instructions) | Path-specific rules (`applyTo`) for API code, tests and the web UI |
| [`AGENTS.md`](AGENTS.md) | Portable instructions for any coding agent |
| [`.github/agents/security-reviewer.agent.md`](.github/agents/security-reviewer.agent.md) | Custom agent: security-focused reviewer with scoped tools |
| [`.github/prompts/new-endpoint.prompt.md`](.github/prompts/new-endpoint.prompt.md) | Reusable prompt: scaffold an endpoint + tests |
| [`.github/skills/release-notes/`](.github/skills/release-notes) | Agent skill: drafts release notes from merged PRs via a script |
| [`.github/workflows/copilot-setup-steps.yml`](.github/workflows/copilot-setup-steps.yml) | Pre-installs dependencies for Copilot cloud agent |
| [`.vscode/mcp.json`](.vscode/mcp.json) | MCP servers: GitHub (remote) and Playwright (browser testing) |

## Run it locally

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run uvicorn app.main:app --reload
```

Open <http://127.0.0.1:8000> and try tracking `DF100000002NL`.
API docs are at <http://127.0.0.1:8000/docs>.

```bash
uv run ruff check . && uv run ruff format --check .   # lint & format
uv run pytest -q                                      # tests
```

## API

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/health` | Liveness check |
| `GET` | `/api/parcels?limit=50` | Most recent parcels |
| `GET` | `/api/parcels/{tracking_id}` | Parcel details and tracking timeline |
| `POST` | `/api/parcels` | Register a new parcel |
| `POST` | `/api/parcels/{tracking_id}/events` | Add a tracking event (updates status) |
