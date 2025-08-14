from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_ok():
    r = client.get("/health")
    assert r.status_code == 200
    data = r.json()
    assert data["success"] is True
    assert data["status"] == "ok"
    assert "La API está funcionando correctamente" in data["message"]


def test_root_message():
    r = client.get("/")
    assert r.status_code == 200
    data = r.json()
    assert data["success"] is True
    assert "Bienvenido" in data["message"]
    assert isinstance(data["endpoints"], list)


def test_sum_endpoint():
    r = client.get("/sum", params={"a": 2, "b": 3})
    assert r.status_code == 200
    data = r.json()
    assert data["success"] is True
    assert data["a"] == 2
    assert data["b"] == 3
    assert data["result"] == 5
    assert "La suma de 2 + 3 es 5" in data["message"]


def test_items_invalid_id():
    r = client.get("/items/0")
    assert r.status_code == 400
    assert r.json()["detail"] == "item_id debe ser > 0"

def test_items_valid_id():
    r = client.get("/items/5")
    assert r.status_code == 200
    data = r.json()
    assert data["success"] is True
    assert data["item"]["id"] == 5
    assert data["item"]["name"] == "item-5"
    assert "recuperado correctamente" in data["message"]

def test_update_status():
    r = client.get("/update-status")
    assert r.status_code == 200
    data = r.json()
    assert "success" in data
    assert "last_update" in data
    assert "message" in data
