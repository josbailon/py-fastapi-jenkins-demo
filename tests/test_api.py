from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_ok():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}

def test_root_message():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json().get("message") == "Hello, World"

def test_sum_endpoint():
    r = client.get("/sum", params={"a": 2, "b": 3})
    assert r.status_code == 200
    assert r.json() == {"result": 5}

def test_items_invalid_id():
    r = client.get("/items/0")
    assert r.status_code == 400
    assert r.json()["detail"] == "item_id debe ser > 0"
