---
applyTo: "tests/**/*.py"
---
# Testing guidelines

- Use the `client` fixture from `tests/conftest.py`; it gives every test a fresh,
  seeded SQLite database, so tests are independent.
- Seeded tracking IDs: `DF100000001NL` (delivered) … `DF100000005NL` (registered).
- Name tests `test_<behaviour>` and assert on status codes *and* response bodies.
- For pure functions, write plain unit tests without the HTTP client and cover
  edge cases (weekends, boundaries, invalid input).
