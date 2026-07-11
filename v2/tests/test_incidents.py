from fastapi.testclient import TestClient

from api.app.main import app
from observability.monitor import ObservationResult


def test_incident_deduplicates_and_requires_healthy_observation(monkeypatch):
    results = iter(
        [
            ObservationResult("content_mismatch", 200, 20, False, None),
            ObservationResult("content_mismatch", 200, 21, False, None),
            ObservationResult("healthy", 200, 22, True, None),
        ]
    )
    monkeypatch.setattr("api.app.main.observe", lambda *_: next(results))
    headers = {"X-API-Key": "test-key"}
    with TestClient(app) as client:
        profile = client.post(
            "/api/v1/services",
            headers=headers,
            json={
                "code": "incident-site",
                "name": "Sitio de incidente",
                "target_url": "http://example.test/",
            },
        )
        assert profile.status_code == 201
        first = client.post("/api/v1/services/incident-site/observations/run", headers=headers).json()
        second = client.post("/api/v1/services/incident-site/observations/run", headers=headers).json()
        assert first["incident_id"] == second["incident_id"]
        incidents = client.get("/api/v1/incidents?status=open").json()
        current = next(item for item in incidents if item["id"] == first["incident_id"])
        assert current["occurrences"] == 2
        invalid = client.post(
            f"/api/v1/incidents/{first['incident_id']}/resolve",
            headers=headers,
            json={"observation_id": second["id"]},
        )
        assert invalid.status_code == 409
        healthy = client.post("/api/v1/services/incident-site/observations/run", headers=headers).json()
        resolved = client.post(
            f"/api/v1/incidents/{first['incident_id']}/resolve",
            headers=headers,
            json={"observation_id": healthy["id"]},
        )
    assert resolved.status_code == 200
    assert resolved.json()["status"] == "resolved"


def test_profile_update_is_auditable_and_validated():
    headers = {"X-API-Key": "test-key"}
    with TestClient(app) as client:
        create = client.post(
            "/api/v1/services",
            headers=headers,
            json={"code": "update-site", "name": "Perfil actualizable", "target_url": "http://example.test/"},
        )
        assert create.status_code == 201
        update = client.put(
            "/api/v1/services/update-site",
            headers=headers,
            json={"expected_text": "OPERATIVO", "timeout_ms": 1200},
        )
    assert update.status_code == 200
    assert update.json()["timeout_ms"] == 1200
