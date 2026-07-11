from fastapi.testclient import TestClient

from api.app.main import app
from observability.monitor import ObservationResult
from remediacion.engine import RemediationError, execute


def test_engine_rejects_actions_outside_the_allowlist():
    try:
        execute("delete_data", "http://internal.invalid/control/restore", "x" * 32)
    except RemediationError as exc:
        assert str(exc) == "action_not_allowed"
    else:  # pragma: no cover - explicit protection against an unsafe regression
        raise AssertionError("An action outside the allowlist was accepted")


def test_controlled_remediation_revalidates_and_resolves(monkeypatch):
    results = iter(
        [
            ObservationResult("content_mismatch", 200, 20, False, None),
            ObservationResult("healthy", 200, 18, True, None),
        ]
    )
    monkeypatch.setattr("api.app.main.observe", lambda *_: next(results))
    monkeypatch.setattr("api.app.main.execute_remediation", lambda *_: {"state": "OPERATIVO"})
    headers = {"X-API-Key": "test-key"}
    with TestClient(app) as client:
        created = client.post(
            "/api/v1/services",
            headers=headers,
            json={"code": "remediate-site", "name": "Sitio remediable", "target_url": "http://example.test/"},
        )
        assert created.status_code == 201
        observation = client.post("/api/v1/services/remediate-site/observations/run", headers=headers).json()
        response = client.post(
            f"/api/v1/incidents/{observation['incident_id']}/remediate",
            headers=headers,
            json={"action": "restore_controlled_site"},
        )
        attempts = client.get(f"/api/v1/incidents/{observation['incident_id']}/remediations")
    assert response.status_code == 200
    assert response.json()["status"] == "resolved"
    assert response.json()["executed"] is True
    assert attempts.json()[0]["reason"] == "revalidated_healthy"


def test_disallowed_remediation_is_audited_and_escalated(monkeypatch):
    monkeypatch.setattr(
        "api.app.main.observe",
        lambda *_: ObservationResult("content_mismatch", 200, 20, False, None),
    )
    headers = {"X-API-Key": "test-key"}
    with TestClient(app) as client:
        created = client.post(
            "/api/v1/services",
            headers=headers,
            json={"code": "escalate-site", "name": "Sitio escalable", "target_url": "http://example.test/"},
        )
        assert created.status_code == 201
        observation = client.post("/api/v1/services/escalate-site/observations/run", headers=headers).json()
        response = client.post(
            f"/api/v1/incidents/{observation['incident_id']}/remediate",
            headers=headers,
            json={"action": "delete_data"},
        )
    assert response.status_code == 200
    assert response.json()["status"] == "escalated"
    assert response.json()["executed"] is False
    assert response.json()["reason"] == "action_not_allowed"
