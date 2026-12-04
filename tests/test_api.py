from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_questions_endpoint():
    response = client.get("/api/v1/questions")
    assert response.status_code == 200
    assert any(item["key"] == "fever" for item in response.json())

def test_disclaimer_required():
    response = client.post("/api/v1/sessions", json={"disclaimer_accepted": False})
    assert response.status_code == 400

def test_screening_remains_unvalidated():
    created = client.post("/api/v1/sessions", json={"disclaimer_accepted": True})
    assert created.status_code == 201
    session_id = created.json()["id"]
    screened = client.post(f"/api/v1/sessions/{session_id}/screen")
    assert screened.status_code == 200
    assert screened.json()["outcome"] == "rules_not_configured"
    assert screened.json()["clinical_validation_status"] == "not_validated"
