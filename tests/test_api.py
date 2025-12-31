from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "VSMK API Abuse Shield is Active", "status": "Protected"}

def test_simulate_request():
    response = client.post(
        "/simulate/request",
        json={"token": "TEST_TOKEN", "endpoint": "/api/test", "method": "GET"},
        headers={"X-API-Token": "TEST_TOKEN"}
    )
    assert response.status_code == 200
    assert response.json()["status"] == "logged"

def test_dashboard_load():
    response = client.get("/dashboard")
    assert response.status_code == 200
    assert "VSMK" in response.text
