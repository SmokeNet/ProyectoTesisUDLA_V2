from __future__ import annotations

from fastapi.testclient import TestClient

from api.app.main import app
from observability.monitor import ObservationResult
from observability.rules import classify


def test_rule_classification_is_explicit():
    assert classify(ObservationResult("healthy", 200, 10, True, None)) == "observation_healthy"
    assert classify(ObservationResult("content_mismatch", 200, 10, False, None)) == "content_mismatch"
    assert classify(ObservationResult("timeout", None, 5000, None, "timeout")) == "timeout"
    assert classify(ObservationResult("http_error", 503, 10, None, "HTTP 503")) == "http_error"


def test_profile_manual_observation_and_persistence(monkeypatch):
    monkeypatch.setattr(
        "api.app.main.observe",
        lambda *_: ObservationResult("healthy", 200, 42, True, None),
    )
    with TestClient(app) as client:
        headers = {"X-API-Key": "test-key"}
        create = client.post(
            "/api/v1/services",
            headers=headers,
            json={
                "code": "site-v2",
                "name": "Sitio vigilado V2",
                "target_url": "http://example.test/",
                "expected_text": "OPERATIVO",
                "timeout_ms": 5000,
            },
        )
        assert create.status_code == 201
        observed = client.post("/api/v1/services/site-v2/observations/run", headers=headers)
        assert observed.status_code == 201
        assert observed.json()["rule_result"] == "observation_healthy"
        listing = client.get("/api/v1/observations")
    assert listing.status_code == 200
    assert listing.json()[0]["response_ms"] == 42


def test_profile_requires_write_key():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/services",
            json={"code": "unauthorized", "name": "No autorizado", "target_url": "http://example.test/"},
        )
    assert response.status_code == 401
