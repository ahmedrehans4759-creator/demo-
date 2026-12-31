# ML Experiment Tracker API
A local SQLite-backed experiment registry.

Run: `uvicorn app:app --app-dir projects/04-ml-experiment-tracker --reload`. Use POST `/runs` with `{"name":"baseline","accuracy":0.87,"training_seconds":35}`; inspect GET `/runs` and `/summary`.
The database is created beside the app file. This is a local prototype, not a multi-user production service.
