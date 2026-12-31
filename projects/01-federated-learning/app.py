"""Educational weighted federated aggregation API. Synthetic updates only."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Federated Learning Lab API", version="1.0.0",
              description="A toy weighted-averaging service; not a secure aggregation protocol.")

class ClientUpdate(BaseModel):
    client_id: str = Field(min_length=1, max_length=64)
    weight: float = Field(gt=0, le=1_000_000)
    parameters: list[float] = Field(min_length=1, max_length=10_000)

class AggregateRequest(BaseModel):
    clients: list[ClientUpdate] = Field(min_length=1, max_length=100)

@app.get("/health")
def health():
    return {"status": "ok", "service": "federated-learning-lab"}

@app.post("/aggregate")
def aggregate(payload: AggregateRequest):
    size = len(payload.clients[0].parameters)
    if any(len(c.parameters) != size for c in payload.clients):
        raise HTTPException(422, "All client parameter vectors must have equal length.")
    total = sum(c.weight for c in payload.clients)
    if total <= 0:
        raise HTTPException(422, "Total client weight must be positive.")
    result = [sum(c.parameters[i] * c.weight for c in payload.clients) / total
              for i in range(size)]
    return {"aggregated_parameters": result, "clients": len(payload.clients),
            "total_weight": total, "method": "weighted_average",
            "privacy_note": "Toy aggregation only; updates are not encrypted or differentially private."}
