from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_health():
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.json() == {"ok": True}

def test_valid_payload():
    response = client.post("/v1/process", json={"text": "Bonjour"})
    assert response.status_code == 200
    assert response.json()["backend"] == "fixture"

def test_wrong_key():
    response = client.post("/v1/process", json={"transcript": "Bonjour"})
    assert response.status_code == 422
