---
description: Scaffold a new ParcelPilot API endpoint with model, route and tests
agent: agent
---

Add a new endpoint to ParcelPilot: ${input:endpoint:Describe the endpoint, e.g. GET /api/parcels/{tracking_id}/eta returns the delivery window}

Follow the repository conventions in [copilot-instructions](../copilot-instructions.md) and
[python-api instructions](../instructions/python-api.instructions.md):

1. Add any request/response Pydantic models to `app/models.py`.
2. Put business logic in a pure function in its own module under `app/`.
3. Add the route in `app/main.py` using the `Db` dependency and parameterized SQL.
4. Add unit tests for the logic and API tests using the `client` fixture.
5. Run `uv run ruff check . && uv run ruff format . && uv run pytest -q` and fix any failures.
6. Summarise the change and suggest a PR title.
