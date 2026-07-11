from fastapi.testclient import TestClient

from api.app.main import app


def test_liveness_and_database_readiness():
    with TestClient(app) as client:
        live = client.get("/health/live")
        ready = client.get("/health/ready")
        status = client.get("/api/v1/status")
    assert live.status_code == 200
    assert live.json()["status"] == "ok"
    assert ready.status_code == 200
    assert ready.json()["database"] == "sqlite"
    assert status.json()["source"] == "measured"
