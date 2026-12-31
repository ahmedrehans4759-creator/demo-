"""Configurable cloud cost estimator; rates are user-supplied examples, not provider prices."""
from fastapi import FastAPI
from pydantic import BaseModel, Field

app=FastAPI(title="Cloud Cost Optimizer API",version="1.0.0")
class Estimate(BaseModel):
    compute_hours: float = Field(ge=0, le=1_000_000)
    storage_gb_month: float = Field(ge=0, le=10_000_000)
    requests_millions: float = Field(ge=0, le=10_000_000)
    compute_rate: float = Field(ge=0, le=100_000)
    storage_rate: float = Field(ge=0, le=100_000)
    request_rate: float = Field(ge=0, le=100_000)

@app.get("/health")
def health():
    return {"status":"ok","currency":"USD"}

@app.post("/estimate")
def estimate(x: Estimate):
    compute=x.compute_hours*x.compute_rate
    storage=x.storage_gb_month*x.storage_rate
    requests=x.requests_millions*x.request_rate
    total=compute+storage+requests
    return {"currency":"USD","monthly_total":round(total,2),
            "breakdown":{"compute":round(compute,2),"storage":round(storage,2),
                         "requests":round(requests,2)},
            "assumptions":"Illustrative user-entered rates only; not official cloud-provider pricing."}
