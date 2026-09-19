# Milestone 04: Database and Containerization

## Goal

Replace the in-memory dictionary with Postgres, and make the whole thing run with one command on a machine that has nothing installed but Docker.

Milestone 02 promised that swapping the repository would touch nothing outside the repository module. This milestone collects on that promise. If it turns out to be false, the fix belongs in the layering, not in the database code.

No AI is called here. Milestone 03 is deliberately deferred.

## Prerequisites from Milestone 02

Close these before starting. They are load-bearing.

- `get_memory` is `@lru_cache`'d (`app/repositories/memory.py`), so every test shares one dict. Tests currently pass in the order they happen to run in. Fix this with a `conftest.py` fixture and `app.dependency_overrides` *before* writing new tests, not after.
- `generate_content_hash` and `generate_dataset_id` live in `app/repositories/data_engine.py` but neither stores nor retrieves anything. Dataset identity is a domain rule. When `data_engine.py` is rewritten against SQLAlchemy, these two are the only functions with no reason to change — which is the argument for moving them to `app/core/` first.
- `ensure_not_duplicate` and `ensure_exists` are business rules sitting in the storage layer. Decide whether they belong to the service before the storage layer changes shape underneath them.
- The 409, 413, 415 and 404 responses are raised inside handlers, so they do not appear in the OpenAPI schema. A generated client has no idea they exist.

## Learning Focus

- What a container actually is, and how it differs from a virtual machine
- Images, volumes, ports, and networks as four separate ideas
- Why a named volume is the difference between a database and a scratch pad
- The repository pattern paying for itself, or not
- Session-per-request as a dependency, and why a session is not a connection
- Schema migrations as version control for the database
- Serializing a domain object that was never designed to be stored

## Sequencing

The database container comes before the database code, and the app container comes last. Each step is small enough to finish in a sitting, and no step is blocked on the one after it.

### Step 1 — Postgres in Compose

One file, `compose.yaml`, one service. No Dockerfile yet.

1. Pin the image to a major version. Never `latest`. Be able to explain why this matters more for a database than for an application.
2. Set the three environment variables the official image self-initializes from. Find them in the image's own README. Note that they apply on *first boot only* — this confuses everyone exactly once.
3. Map the port as `host:container`. Get the direction right.
4. Mount a named volume onto the image's data directory. Skip this and `docker compose down` takes the data with it.
5. Bring it up detached, then prove it is real: exec into the container, open `psql`, run `\dt`, see an empty database.

Do not write any Python in this step.

### Step 2 — Postgres via SQLAlchemy

The actual work. Nothing here should require touching `app/api/` or `app/services/`. If it does, that is the finding.

1. Add SQLAlchemy 2.0 and a Postgres driver. Decide async or sync deliberately — the services are already `async`, so a sync driver means blocking the event loop. Write one sentence in the README justifying the choice.
2. Decide how `Dataset.df` gets stored. This is the decision that shapes everything else, and there is no obvious answer:
   - store the original CSV bytes and re-parse on read
   - serialize the frame to Parquet in a `BYTEA` column
   - write a real table per dataset, columns and all

   Evaluate each against one concrete question: *what does "give me rows 500-600 of dataset X" cost?* Then against a second: *what happens when a column name is not a legal SQL identifier?*
3. The `DatasetProfile` is a Pydantic model. It maps to `JSONB` cleanly. Consider whether that is a shortcut you will regret when someone wants to filter datasets by row count.
4. Write the SQLAlchemy models. They are not the same objects as `app/core/dataset.py`, and they should not be. One is your domain, one is your storage. Translating between them is a real function that deserves a name.
5. Add a session-per-request dependency. It replaces `get_memory`. Note that a session is not a connection, and that its lifetime is the request, not the app.
6. Write a `Postgres` repository class with the same five methods as `Memory`: `save`, `get`, `exists`, `get_all`, `delete`. The route and service code should not be able to tell which one it got.
7. Add Alembic and generate the first migration. Creating tables from model metadata at startup works right up until the schema changes, and then it does not.

### Step 3 — The App Image

1. Write a `Dockerfile`. Order the instructions so a code change does not invalidate the dependency layer. This is most of why a Dockerfile is slow or fast.
2. Add the app as a second service in `compose.yaml`.
3. The app now reaches Postgres by *service name*, not `localhost`. Understand why before the connection string bites you.
4. Add a healthcheck to the database service and make the app depend on it. Postgres accepting TCP connections and Postgres being ready to answer queries are not the same moment.
5. `.env` is gitignored. Work out how configuration reaches the container, and how it will reach a machine that is not yours.

### Step 4 — Contract Cleanup

Small, and it makes the API honest.

1. Declare the non-200 responses on the route decorators so they land in the OpenAPI schema.
2. Import `openapi.json` into Postman as a collection rather than hand-building the requests. These are the same task.

## Acceptance Criteria

- `docker compose up` from a clean checkout produces a working API and a working database.
- Data survives `docker compose down` followed by `docker compose up`.
- Data does *not* survive `docker compose down -v`. Know why.
- `app/api/` and `app/services/` are unchanged by the storage swap, except where the dependency is wired.
- Both repository implementations satisfy the same interface, and the tests say so.
- Tests pass in any order, and pass on a machine where the database container has never been started.
- `uv run pytest` passes.
- `uv run ruff check .` passes.
- The OpenAPI schema lists every status code the API can return.
- `app/ai/` is still empty.

## Relevant Reading

- Docker overview: https://docs.docker.com/get-started/docker-overview/
- Postgres image README: https://hub.docker.com/_/postgres
- Compose file reference: https://docs.docker.com/reference/compose-file/
- Dockerfile reference: https://docs.docker.com/reference/dockerfile/
- Docker build best practices: https://docs.docker.com/build/building/best-practices/
- SQLAlchemy 2.0 ORM quickstart: https://docs.sqlalchemy.org/en/20/orm/quickstart.html
- FastAPI SQL databases: https://fastapi.tiangolo.com/tutorial/sql-databases/
- Alembic tutorial: https://alembic.sqlalchemy.org/en/latest/tutorial.html
- FastAPI additional responses: https://fastapi.tiangolo.com/advanced/additional-responses/
- Postgres JSON types: https://www.postgresql.org/docs/current/datatype-json.html

## Coaching Questions

- A container and a virtual machine both "isolate" your app. What does the container *not* carry, and what does it borrow from the host instead?
- You omit the `ports` mapping entirely. The app container can still reach Postgres. Who can no longer reach it, and is that a loss or a feature?
- `docker compose down` versus `docker compose down -v`. Which one have you just run, and can you tell from the output before it is too late?
- Milestone 02 claimed the repository swap would touch one module. Count the files you actually changed. If it is more than one, what coupled them — and was the coupling in the code, or in the tests?
- Your `Dataset` holds a pandas `DataFrame`. Postgres has no such type. Whatever you chose in Step 2, name the query it makes expensive.
- Two requests upload the same file at the same moment. The dictionary had a race condition you could ignore. Does Postgres remove it, or just move it? Where would you put the constraint?
- `ensure_not_duplicate` does a read, then `save_dataset` does a write. Between those two lines, what is another request allowed to do?
- A session is opened per request. What happens to an open session when a handler raises `HTTPException` on line three of five?
- You generate the schema from your models at startup. It works. Describe the first Monday morning on which it does not.
- The tests used a dictionary and were fast. What do they use now, and what did that cost in seconds? Is the thing you are testing still the thing you care about?
