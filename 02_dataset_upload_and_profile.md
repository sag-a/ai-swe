# Milestone 02: Dataset Upload and Profile

## Goal

Accept a messy sales CSV over HTTP, hold onto it, and describe what is wrong with it.

This milestone introduces the first real user workflow. It also introduces the first real temptation to write bad code: file handling, parsing, and statistics all want to live in the route handler. They must not.

No cleaning happens here. No AI is called here. You are building the *evidence* that Milestone 03 will act on.

## Prerequisites from Milestone 01

Close these before starting. They are load-bearing for this milestone.

- `app/core/config.py` is empty. It needs a `Settings` class. This milestone gives it its first real job: an upload size limit and an allowed-extensions list.
- `app/schemas/`, `app/services/`, `app/repositories/`, and `app/ai/` do not exist yet. You will fill three of the four here.

## Learning Focus

- Multipart file upload and why it is not just another JSON body
- Validating untrusted input before it reaches your logic
- Choosing the right HTTP status code for each distinct failure
- The repository pattern, and why it is worth using *before* you have a database
- Keeping a service pure enough to test without HTTP
- Data profiling as a deliberate product decision, not a statistics dump

## Tasks

1. Add `pandas` as a dependency. Check whether multipart form support is already available to you before adding anything for it — `fastapi[standard]` may already cover it. Confirm rather than assume.

2. Define your schemas in `app/schemas/`. At minimum you need:
   - a response for upload, carrying a generated `dataset_id`, the original filename, row count, and column count
   - a per-column profile
   - a whole-dataset profile that contains a list of per-column profiles

3. Implement `POST /datasets/upload`.
   - Accepts one CSV file as multipart form data.
   - Generates a `dataset_id` (a UUID is fine).
   - Rejects bad input before parsing. See Acceptance Criteria for which failures matter.

4. Implement an in-memory repository in `app/repositories/`.
   - It stores the parsed dataset against its `dataset_id` and retrieves it.
   - Give it a narrow interface: something like `save`, `get`, and a way to signal "not found".
   - It will be replaced by a real database in Milestone 04. Write it so that replacement touches nothing outside the repository module.

5. Implement a profiling service in `app/services/`.
   - Input: a parsed dataset. Output: your profile schema.
   - It must not import FastAPI, must not raise `HTTPException`, and must not know that HTTP exists.

6. Implement `GET /datasets/{dataset_id}/profile`.
   - Returns the profile for a previously uploaded dataset.
   - Returns `404` for an unknown `dataset_id`.

7. Decide when profiling runs — at upload time, or on demand when the profile is requested. Write one sentence in the README justifying your choice. There is a defensible answer either way; an unexamined answer is the wrong one.

8. Write the tests. Every endpoint gets at least one happy path and one failure path, per the project rules. You will want a small malformed CSV fixture.

## What the Profile Must Surface

The point of a profile is to feed Milestone 03's cleaning suggestions. A profile that reports only `mean` and `count` is useless for that. Per column, report at least:

- column name and inferred type
- count and percentage of missing values
- number of distinct values
- a few sample values

And surface the *problems*, because these are what get cleaned later:

- columns where the inferred type is inconsistent with the contents (numbers stored as text, mixed date formats)
- values with leading or trailing whitespace
- fully empty columns
- duplicate rows
- for numeric columns, min, max, and mean

Do not attempt to fix any of this. Report it.

## Acceptance Criteria

- `POST /datasets/upload` accepts a valid CSV and returns `201` with a `dataset_id`.
- `GET /datasets/{dataset_id}/profile` returns the profile for that id.
- Unknown `dataset_id` returns `404`.
- A non-CSV file is rejected.
- A file over the configured size limit is rejected.
- An empty file, and a file that is not parseable as CSV, are both rejected.
- Each of the rejections above uses a status code you can justify. They are not all the same code, and none of them is `500`.
- No profiling logic lives in a route handler.
- No storage logic lives in a service.
- The profiling service is tested directly, without going through the API.
- `uv run pytest` passes.
- `uv run ruff check .` passes.
- `app/ai/` is still empty.

## Relevant Reading

- FastAPI request files: https://fastapi.tiangolo.com/tutorial/request-files/
- FastAPI handling errors: https://fastapi.tiangolo.com/tutorial/handling-errors/
- FastAPI dependencies: https://fastapi.tiangolo.com/tutorial/dependencies/
- Pydantic settings: https://docs.pydantic.dev/latest/concepts/pydantic_settings/
- pandas `read_csv`: https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html
- pytest fixtures: https://docs.pytest.org/en/stable/how-to/fixtures.html
- HTTP status codes, 4xx: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status#client_error_responses

## Coaching Questions

- A 4GB file is uploaded. What happens to your process? At what point in your code would you like to have found out?
- You reject a non-CSV upload. Did you check the filename extension, the declared content type, or the actual bytes? Which of those three can a caller lie about?
- `400`, `413`, `415`, `422`. Which of your rejections maps to which, and what distinguishes `400` from `422` here?
- Your repository is a dictionary today and a database in Milestone 04. Which files should have to change when you swap it? If the answer is more than one, what coupled them?
- The profiling service must not raise `HTTPException`. So how does the route learn that the dataset was not found, and turn that into a `404`?
- Two users upload files at the same time. Is your in-memory store safe? Does it survive a restart? Are either of those a problem *yet*?
- You inferred that a column is numeric. On what evidence? What does your code do with a column that is 99% integers and 1% the string `"N/A"`?
- Which of the things you are reporting in the profile would actually change a cleaning decision in Milestone 03? Anything that would not, why is it in the response?
