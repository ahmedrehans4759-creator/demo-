"""Smoke tests for all six independent API applications."""
import importlib.util
from pathlib import Path
from fastapi.testclient import TestClient

ROOT=Path(__file__).resolve().parents[1]
APPS={
 "federated":"projects/01-federated-learning/app.py",
 "knowledge":"projects/02-knowledge-search/app.py",
 "vision":"projects/03-vision-studio/app.py",
 "tracker":"projects/04-ml-experiment-tracker/app.py",
 "matrix":"projects/05-matrix-compute/app.py",
 "cloud":"projects/06-cloud-cost-optimizer/app.py",
}
def client(name):
    spec=importlib.util.spec_from_file_location("project_"+name,ROOT/APPS[name])
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return TestClient(module.app)

def test_federated_aggregation():
    c=client("federated")
    r=c.post("/aggregate",json={"clients":[
      {"client_id":"a","weight":2,"parameters":[1,2]},
      {"client_id":"b","weight":1,"parameters":[4,5]}]})
    assert r.status_code==200
    assert r.json()["aggregated_parameters"]==[2.0,3.0]

def test_knowledge_search():
    r=client("knowledge").post("/search",json={"query":"federated client"})
    assert r.status_code==200 and r.json()["results"]

def test_vision_rejects_unknown_filter():
    r=client("vision").post("/transform/not-a-filter",files={"file":("x.png",b"bad","image/png")})
    assert r.status_code==400

def test_tracker_create_and_list(tmp_path,monkeypatch):
    import importlib.util
    spec=importlib.util.spec_from_file_location("project_tracker",ROOT/APPS["tracker"])
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    monkeypatch.setattr(module,"DB",tmp_path/"test.db")
    c=TestClient(module.app)
    r=c.post("/runs",json={"name":"baseline","accuracy":0.9,"training_seconds":12})
    assert r.status_code==201 and c.get("/runs").json()["runs"][0]["name"]=="baseline"

def test_matrix_multiplication():
    r=client("matrix").post("/multiply",json={"a":[[1,2],[3,4]],"b":[[5,6],[7,8]]})
    assert r.status_code==200 and r.json()["result"]==[[19,22],[43,50]]

def test_cloud_estimate():
    r=client("cloud").post("/estimate",json={"compute_hours":10,"storage_gb_month":5,"requests_millions":2,"compute_rate":1,"storage_rate":2,"request_rate":3})
    assert r.status_code==200 and r.json()["monthly_total"]==26.0
