"""SQLite-backed experiment tracker for learning and local development."""
import sqlite3
from pathlib import Path
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

DB = Path(__file__).with_name("experiments.db")
app = FastAPI(title="ML Experiment Tracker API", version="1.0.0")

def connect():
    db=sqlite3.connect(DB)
    db.row_factory=sqlite3.Row
    db.execute("""CREATE TABLE IF NOT EXISTS runs (
      id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL,
      accuracy REAL NOT NULL, training_seconds REAL NOT NULL)""")
    return db

class RunIn(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    accuracy: float = Field(ge=0, le=1)
    training_seconds: float = Field(gt=0, le=10_000_000)

@app.get("/health")
def health():
    with connect() as db:
        count=db.execute("SELECT COUNT(*) FROM runs").fetchone()[0]
    return {"status":"ok","runs":count}

@app.post("/runs", status_code=201)
def create_run(run: RunIn):
    with connect() as db:
        cur=db.execute("INSERT INTO runs(name,accuracy,training_seconds) VALUES(?,?,?)",
                       (run.name,run.accuracy,run.training_seconds))
        row=db.execute("SELECT * FROM runs WHERE id=?",(cur.lastrowid,)).fetchone()
        return dict(row)

@app.get("/runs")
def list_runs():
    with connect() as db:
        rows=db.execute("SELECT * FROM runs ORDER BY id DESC").fetchall()
        return {"runs":[dict(r) for r in rows]}

@app.get("/summary")
def summary():
    with connect() as db:
        row=db.execute("SELECT COUNT(*) n, MAX(accuracy) best, AVG(accuracy) average FROM runs").fetchone()
    return {"count":row["n"],"best_accuracy":row["best"],"average_accuracy":row["average"]}
