# Cloud Cost Optimizer API
Azure cloud-economics-inspired estimator using configurable rates.

Run: `uvicorn app:app --app-dir projects/06-cloud-cost-optimizer --reload`. POST `/estimate` with compute hours, storage GB-month, requests in millions and three unit rates.
Rates are supplied by the caller and illustrative only, not live or official provider pricing.
