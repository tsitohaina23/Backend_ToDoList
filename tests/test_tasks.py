import json
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_and_list_tasks():
    payload = {"title":"Test Task ", "description":"A simple task","priority":1}
    r = client.post("/tasks/",json=payload)
    assert r.status_code == 201, r.text
    data = r.json()
    assert data["title"] == payload["title"]
    tid = data["id"]
    r2 = client.get("/tasks?skip=0&limit=10")
    assert r2.status_code == 200
    items = r2.json()
    assert any(x["id"] == tid for x in items)