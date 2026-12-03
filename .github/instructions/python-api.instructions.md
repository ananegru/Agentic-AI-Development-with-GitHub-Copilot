---
applyTo: "app/**/*.py"
---
# FastAPI / Python guidelines

- Declare request and response bodies as Pydantic models in `app/models.py`; use
  `Field(...)` constraints for validation instead of manual checks.
- Inject the database with the `Db` dependency (`Annotated[sqlite3.Connection, Depends(get_db)]`).
- Return `HTTPException` with the constants from `fastapi.status` for errors
  (e.g. `status.HTTP_404_NOT_FOUND`) and a human-readable `detail`.
- SQL must use `?` placeholders with a parameter tuple – never string formatting.
- Timestamps are timezone-aware UTC ISO-8601 strings.
- Keep route handlers thin; put non-trivial logic (e.g. calculations) in its own module
  with pure, unit-testable functions.
