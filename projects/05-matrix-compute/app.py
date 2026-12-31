"""NumPy-backed matrix multiplication API with shape and size limits."""
import numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app=FastAPI(title="Matrix Compute Lab API",version="1.0.0")
class MatrixRequest(BaseModel):
    a: list[list[float]] = Field(min_length=1, max_length=64)
    b: list[list[float]] = Field(min_length=1, max_length=64)

def matrix(value):
    try:
        arr=np.asarray(value,dtype=float)
    except (ValueError,TypeError):
        raise HTTPException(422,"Matrix must contain numeric values.")
    if arr.ndim != 2 or not np.isfinite(arr).all():
        raise HTTPException(422,"Matrix must be rectangular and contain finite numbers.")
    if arr.shape[0] > 64 or arr.shape[1] > 64:
        raise HTTPException(422,"Matrix dimensions are limited to 64 by 64.")
    return arr

@app.get("/health")
def health():
    return {"status":"ok","engine":"NumPy CPU"}

@app.post("/multiply")
def multiply(payload: MatrixRequest):
    a,b=matrix(payload.a),matrix(payload.b)
    if a.shape[1] != b.shape[0]:
        raise HTTPException(422,"A columns must equal B rows.")
    result=a @ b
    return {"result":result.tolist(),"shape":list(result.shape),
            "scalar_multiplications":int(a.shape[0]*a.shape[1]*b.shape[1]),
            "engine":"NumPy CPU; no CUDA/GPU execution is claimed."}
