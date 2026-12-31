"""Transparent lexical retrieval API over a small in-memory document collection."""
import re
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Knowledge Search API", version="1.0.0")
DOCUMENTS = [
 {"id":"fed-01","title":"Federated learning","text":"Federated learning trains a shared model using local client updates while raw training examples can remain on each device."},
 {"id":"rag-01","title":"Retrieval augmented generation","text":"Retrieval augmented generation retrieves relevant passages from a knowledge collection and supplies them as context to a language model."},
 {"id":"vision-01","title":"Computer vision","text":"Image preprocessing can resize, crop, normalize and transform images before model inference."},
 {"id":"mlops-01","title":"Experiment tracking","text":"Experiment tracking stores parameters, metrics and artifacts to compare and reproduce machine learning runs."},
 {"id":"gpu-01","title":"GPU computing","text":"Graphics processing units accelerate parallel workloads such as matrix operations used in deep learning."},
 {"id":"cloud-01","title":"Cloud cost management","text":"Cloud costs depend on compute duration, storage, request volume, network transfer, region and discounts."}
]
class SearchRequest(BaseModel):
    query: str = Field(min_length=2, max_length=500)
    limit: int = Field(default=5, ge=1, le=20)

def terms(text):
    return re.findall(r"[a-z0-9]+", text.lower())

@app.get("/health")
def health():
    return {"status":"ok","documents":len(DOCUMENTS)}

@app.post("/search")
def search(payload: SearchRequest):
    q = terms(payload.query)
    if not q:
        return {"query":payload.query,"results":[],"method":"lexical_overlap"}
    results=[]
    for doc in DOCUMENTS:
        words=terms(doc["title"]+" "+doc["text"])
        score=sum(words.count(t) + (3 if t in terms(doc["title"]) else 0) for t in set(q))
        if score:
            results.append({"id":doc["id"],"title":doc["title"],"snippet":doc["text"],"score":score})
    results.sort(key=lambda x:(-x["score"],x["title"]))
    return {"query":payload.query,"results":results[:payload.limit],"method":"lexical_overlap",
            "note":"Keyword retrieval prototype; no embeddings or LLM are used."}
