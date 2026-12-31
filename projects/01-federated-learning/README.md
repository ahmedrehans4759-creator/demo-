# Federated Learning Lab API
Google Research-inspired educational implementation of weighted model-update aggregation.

Run from the repository root after installing `backend/requirements.txt`:
```bash
uvicorn app:app --app-dir projects/01-federated-learning --reload
```
Open `/docs`. POST `/aggregate` with `{"clients":[{"client_id":"a","weight":2,"parameters":[0.2,0.4]},{"client_id":"b","weight":1,"parameters":[0.5,0.7]}]}`.
**Learning scope:** toy weighted averaging only. No secure aggregation, differential privacy, model training or production security.
