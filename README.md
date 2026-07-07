# AI Sales Data Explorer

This workspace is a learning scaffold for a junior AI engineer who will build the app milestone by milestone.

The final app is a Python webapp where users upload messy sales CSV data, the backend profiles and cleans it, and an AI adapter recommends useful visualizations. The important teaching goal is not only "make it work"; it is to practice clean backend structure, validation, testing, and responsible AI boundaries.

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

