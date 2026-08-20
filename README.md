# AI Sales Data Explorer

This workspace is a learning scaffold for a junior AI engineer who will build the app milestone by milestone.

The final app is a Python webapp where users upload messy sales CSV data, the backend profiles and cleans it, and an AI adapter recommends useful visualizations. The important teaching goal is not only "make it work"; it is to practice clean backend structure, validation, testing, and responsible AI boundaries.

## where profiling runs

The profiling happens upon dataset upload; this means that the server will profile any acceptable dataset. The cost is paid by the uploader as they have to wait for the dataset to be profiled before they get an answer(when the user uploads a file - they dont want the profile as a response; they only want the UploadResponse, the best implementation would be to create only the necessary profile needed for the uploadresponse and run the more in depth one that creates the full dataset object when the get dataset request is made. this stays as a TODO for now.). In the current design there is caching (we load the profile in memory). If a user downloads the dataset, changes it abit and then reuploads, the app will create a new entry. The same applies if the user just changes the name of the dataset - new name/edits to the file -> new entry. 

## Milestone Order

1. `milestones/01_project_foundation/markdown.md`
2. `milestones/02_dataset_upload_and_profile/markdown.md`
3. `milestones/03_cleaning_suggestions_and_preview/markdown.md`
4. `milestones/04_import_and_persistence/markdown.md`
5. `milestones/05_chart_suggestions/markdown.md`
6. `milestones/06_frontend_and_acceptance/markdown.md`

## Expected Architecture

Use this shape unless a milestone says otherwise:

```text
app/
  main.py
  api/
    routes/
  core/
    config.py
  db/
    session.py
    models.py
  repositories/
  schemas/
  services/
  ai/
tests/
```

Rules for every milestone:

- Route handlers should stay thin.
- Business rules belong in services.
- Database access belongs in repositories.
- Pydantic schemas define request and response contracts.
- AI output is never trusted directly; validate it before using it.
- Every endpoint gets at least one happy-path test and one failure-path test.

## Final Endpoint Target

- `POST /datasets/upload`
- `GET /datasets/{dataset_id}/profile`
- `POST /datasets/{dataset_id}/cleaning-suggestions`
- `POST /datasets/{dataset_id}/imports`
- `GET /datasets/{dataset_id}/records`
- `POST /datasets/{dataset_id}/chart-suggestions`
- `GET /datasets/{dataset_id}/charts/{chart_id}`

### Running the app
To run the app you have to:
1. Install uv (https://docs.astral.sh/uv/getting-started/installation/)
2. Install dependencies:
   ```bash
   uv sync
3. Start the server:
uv run uvicorn app.main:app --reload (or uv run fastapi dev, i have setup the app entrypoint in your toml files)
4. The API is at http://localhost:8000, interactive docs at http://localhost:8000/docs
5. To run the tests:
  - uv run pytest
  - uv run ruff check .
