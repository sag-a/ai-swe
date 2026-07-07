# Milestone 01: Project Foundation

## Goal

Create the basic FastAPI project structure and prove the app can run, be tested, and be extended without becoming messy.

This milestone should not implement the sales workflow yet. It creates the skeleton that later milestones will fill in.

## Learning Focus

- Python project layout
- FastAPI app creation
- Pydantic settings and schemas
- Thin route handlers
- Test setup with pytest
- Separation between routes, services, repositories, schemas, and adapters

## Tasks

1. Create a Python project using `uv`.
2. Add initial dependencies:
   - `fastapi`
   - `uvicorn`
   - `pydantic`
   - `pydantic-settings`
   - `pytest`
   - `httpx`
   - `ruff`
3. Create this starter structure:

   ```text
   app/
     main.py
     api/
       routes/
         health.py
     core/
       config.py
     schemas/
     services/
     repositories/
     ai/
   tests/
     test_health.py
   ```

4. Implement `GET /health`.
5. Add an app factory function, for example `create_app()`.
6. Add a pytest test for `GET /health`.
7. Add a short project README section explaining how to run the app and tests.

## Acceptance Criteria

- `uv run uvicorn app.main:app --reload` starts the app.
- `GET /health` returns a small JSON response such as `{"status": "ok"}`.
- `uv run pytest` passes.
- `uv run ruff check .` passes.
- No sales-specific code exists yet.

## Relevant Reading

- FastAPI first steps: https://fastapi.tiangolo.com/tutorial/first-steps/
- FastAPI bigger applications: https://fastapi.tiangolo.com/tutorial/bigger-applications/
- Pydantic models: https://docs.pydantic.dev/latest/concepts/models/
- pytest getting started: https://docs.pytest.org/en/stable/getting-started.html

## Coaching Questions

- What code belongs in a route handler?
- Why should app creation be separate from business logic?
- What would become painful if everything lived in `main.py`?

