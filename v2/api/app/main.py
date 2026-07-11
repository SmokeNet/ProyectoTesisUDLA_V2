"""API V2: liveness, readiness y estado consolidado."""

from contextlib import asynccontextmanager
from datetime import datetime, timezone
import logging

from fastapi import Depends, FastAPI, Header, HTTPException, Query, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field, HttpUrl
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select
from sqlalchemy.orm import Session

from .config import ConfigurationError, Settings
from .database import build_engine, check_database, initialize_schema, session_factory
from .logging_config import configure_logging
from .models import AuditEvent, Incident, Observation, RemediationAttempt, Service, utc_now
from observability.incidents import ESCALATED, OPEN, RESOLVED, severity_for
from observability.monitor import observe
from observability.rules import classify
from remediacion.engine import RemediationError, execute as execute_remediation


settings = Settings.from_env()
configure_logging(settings.log_level)
logger = logging.getLogger("v2.api")
engine = build_engine(settings)
SessionLocal = session_factory(engine)


@asynccontextmanager
async def lifespan(_: FastAPI):
    initialize_schema(engine)
    check_database(engine)
    logger.info("api_started env=%s", settings.app_env)
    yield
    engine.dispose()


app = FastAPI(
    title="Ecosistema de Observabilidad V2",
    version="2.0.0",
    lifespan=lifespan,
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=list(settings.cors_allowed_origins),
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "X-API-Key"],
)


class ServiceProfileIn(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    code: str = Field(pattern=r"^[a-z0-9-]{3,80}$")
    name: str = Field(min_length=3, max_length=160)
    target_url: HttpUrl
    expected_text: str | None = Field(default=None, max_length=500)
    timeout_ms: int = Field(default=5000, ge=250, le=30_000)


class IncidentResolutionIn(BaseModel):
    model_config = ConfigDict(extra="forbid")

    observation_id: int = Field(ge=1)


class RemediationIn(BaseModel):
    """Acción solicitada para una remediación explícitamente permitida."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    action: str = Field(pattern=r"^[a-z_]{3,80}$")


class ServiceProfileUpdateIn(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    expected_text: str | None = Field(default=None, max_length=500)
    timeout_ms: int | None = Field(default=None, ge=250, le=30_000)


def get_db():
    with SessionLocal() as session:
        yield session


def require_write_key(x_api_key: str | None = Header(default=None)) -> None:
    import secrets

    if x_api_key is None or not secrets.compare_digest(x_api_key, settings.api_write_key):
        raise HTTPException(status_code=401, detail="invalid_write_key")


def persist_revalidation(db: Session, service: Service) -> Observation:
    """Revalida un servicio y conserva la observación para su trazabilidad."""
    result = observe(service.target_url, service.expected_text, service.timeout_ms)
    rule_result = classify(result)
    observation = Observation(
        service_id=service.id,
        status=result.status,
        http_status=result.http_status,
        response_ms=result.response_ms,
        content_ok=result.content_ok,
        rule_result=rule_result,
        error_detail=result.error_detail,
    )
    service.status = result.status
    db.add(observation)
    db.flush()
    return observation


@app.exception_handler(ConfigurationError)
async def configuration_error(_: Request, exc: ConfigurationError):
    logger.error("configuration_error type=%s", exc.__class__.__name__)
    return JSONResponse(status_code=500, content={"error": "configuration_error"})


@app.get("/health/live", tags=["health"])
def liveness() -> dict[str, str]:
    return {"status": "ok", "component": "api", "version": "2.0.0"}


@app.get("/health/ready", tags=["health"])
def readiness():
    try:
        check_database(engine)
    except SQLAlchemyError:
        logger.warning("database_readiness_failed")
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={"status": "degraded", "database": "unavailable"},
        )
    return {"status": "ok", "database": "mysql" if not settings.database_url.startswith("sqlite") else "sqlite"}


@app.get("/api/v1/status", tags=["status"])
def platform_status() -> dict[str, object]:
    ready = readiness()
    database = "ok" if isinstance(ready, dict) else "unavailable"
    return {
        "status": "ok" if database == "ok" else "degraded",
        "components": {"api": "ok", "database": database},
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "source": "measured",
    }


@app.post("/api/v1/services", status_code=201, dependencies=[Depends(require_write_key)], tags=["services"])
def create_service(profile: ServiceProfileIn, db: Session = Depends(get_db)) -> dict[str, object]:
    if db.scalar(select(Service).where(Service.code == profile.code)) is not None:
        raise HTTPException(status_code=409, detail="service_code_exists")
    service = Service(
        code=profile.code,
        name=profile.name,
        target_url=str(profile.target_url),
        expected_text=profile.expected_text,
        timeout_ms=profile.timeout_ms,
        status="registered",
    )
    db.add(service)
    db.add(AuditEvent(event_type="service_profile_created", component="api", result="ok", detail=profile.code))
    db.commit()
    db.refresh(service)
    return {"id": service.id, "code": service.code, "status": service.status}


@app.get("/api/v1/services", tags=["services"])
def list_services(db: Session = Depends(get_db)) -> list[dict[str, object]]:
    return [
        {
            "id": item.id,
            "code": item.code,
            "name": item.name,
            "target_url": item.target_url,
            "status": item.status,
            "timeout_ms": item.timeout_ms,
        }
        for item in db.scalars(select(Service).order_by(Service.code))
    ]


@app.put("/api/v1/services/{service_code}", dependencies=[Depends(require_write_key)], tags=["services"])
def update_service(service_code: str, payload: ServiceProfileUpdateIn, db: Session = Depends(get_db)) -> dict[str, object]:
    service = db.scalar(select(Service).where(Service.code == service_code))
    if service is None:
        raise HTTPException(status_code=404, detail="service_not_found")
    if payload.expected_text is not None:
        service.expected_text = payload.expected_text
    if payload.timeout_ms is not None:
        service.timeout_ms = payload.timeout_ms
    db.add(AuditEvent(event_type="service_profile_updated", component="api", result="ok", detail=service.code))
    db.commit()
    return {"code": service.code, "expected_text": service.expected_text, "timeout_ms": service.timeout_ms}


@app.post("/api/v1/services/{service_code}/observations/run", status_code=201, dependencies=[Depends(require_write_key)], tags=["observations"])
def run_observation(service_code: str, db: Session = Depends(get_db)) -> dict[str, object]:
    service = db.scalar(select(Service).where(Service.code == service_code))
    if service is None:
        raise HTTPException(status_code=404, detail="service_not_found")
    result = observe(service.target_url, service.expected_text, service.timeout_ms)
    rule_result = classify(result)
    observation = Observation(
        service_id=service.id,
        status=result.status,
        http_status=result.http_status,
        response_ms=result.response_ms,
        content_ok=result.content_ok,
        rule_result=rule_result,
        error_detail=result.error_detail,
    )
    service.status = result.status
    db.add(observation)
    db.flush()
    incident_id: int | None = None
    if result.status != "healthy":
        incident = db.scalar(
            select(Incident).where(
                Incident.service_id == service.id,
                Incident.classification == rule_result,
                Incident.status == OPEN,
            )
        )
        if incident is None:
            incident = Incident(
                service_id=service.id,
                opened_observation_id=observation.id,
                last_observation_id=observation.id,
                classification=rule_result,
                severity=severity_for(result),
                status=OPEN,
            )
            db.add(incident)
            db.flush()
        else:
            incident.last_observation_id = observation.id
            incident.occurrences += 1
        incident_id = incident.id
    db.add(AuditEvent(event_type="synthetic_observation", component="observability", result=rule_result, detail=service.code))
    db.commit()
    db.refresh(observation)
    return {
        "id": observation.id,
        "service": service.code,
        "status": observation.status,
        "http_status": observation.http_status,
        "response_ms": observation.response_ms,
        "content_ok": observation.content_ok,
        "rule_result": observation.rule_result,
        "observed_at": observation.observed_at,
        "incident_id": incident_id,
    }


@app.get("/api/v1/observations", tags=["observations"])
def list_observations(
    limit: int = Query(default=50, ge=1, le=100),
    db: Session = Depends(get_db),
) -> list[dict[str, object]]:
    items = db.scalars(select(Observation).order_by(Observation.id.desc()).limit(limit))
    return [
        {
            "id": item.id,
            "service_id": item.service_id,
            "status": item.status,
            "http_status": item.http_status,
            "response_ms": item.response_ms,
            "content_ok": item.content_ok,
            "rule_result": item.rule_result,
            "error_detail": item.error_detail,
            "observed_at": item.observed_at,
        }
        for item in items
    ]


@app.get("/api/v1/audit-events", tags=["events"])
def list_audit_events(
    limit: int = Query(default=50, ge=1, le=100),
    db: Session = Depends(get_db),
) -> list[dict[str, object]]:
    """Expone bitácora de solo lectura sin secretos ni cuerpos de solicitudes."""
    items = db.scalars(select(AuditEvent).order_by(AuditEvent.id.desc()).limit(limit))
    return [
        {
            "id": item.id,
            "event_type": item.event_type,
            "component": item.component,
            "result": item.result,
            "detail": item.detail,
            "occurred_at": item.occurred_at,
        }
        for item in items
    ]


@app.get("/api/v1/incidents", tags=["incidents"])
def list_incidents(
    incident_status: str | None = Query(default=None, alias="status", pattern="^(open|resolved|escalated)$"),
    db: Session = Depends(get_db),
) -> list[dict[str, object]]:
    query = select(Incident).order_by(Incident.id.desc())
    if incident_status:
        query = query.where(Incident.status == incident_status)
    return [
        {
            "id": item.id,
            "service_id": item.service_id,
            "classification": item.classification,
            "severity": item.severity,
            "status": item.status,
            "occurrences": item.occurrences,
            "opened_at": item.opened_at,
            "closed_at": item.closed_at,
            "last_observation_id": item.last_observation_id,
        }
        for item in db.scalars(query)
    ]


@app.post("/api/v1/incidents/{incident_id}/resolve", dependencies=[Depends(require_write_key)], tags=["incidents"])
def resolve_incident(incident_id: int, payload: IncidentResolutionIn, db: Session = Depends(get_db)) -> dict[str, object]:
    incident = db.get(Incident, incident_id)
    if incident is None:
        raise HTTPException(status_code=404, detail="incident_not_found")
    if incident.status != OPEN:
        raise HTTPException(status_code=409, detail="incident_not_open")
    observation = db.get(Observation, payload.observation_id)
    if observation is None or observation.service_id != incident.service_id or observation.status != "healthy":
        raise HTTPException(status_code=409, detail="verified_healthy_observation_required")
    incident.status = RESOLVED
    incident.last_observation_id = observation.id
    incident.closed_at = utc_now()
    db.add(AuditEvent(event_type="incident_resolved", component="api", result="verified", detail=str(incident.id)))
    db.commit()
    return {"id": incident.id, "status": incident.status, "closed_at": incident.closed_at}


@app.post("/api/v1/incidents/{incident_id}/remediate", dependencies=[Depends(require_write_key)], tags=["remediation"])
def remediate_incident(incident_id: int, payload: RemediationIn, db: Session = Depends(get_db)) -> dict[str, object]:
    """Ejecuta exclusivamente la restauración segura del sitio de laboratorio.

    La API nunca ejecuta comandos de Docker, del anfitrión ni de infraestructura
    externa. Cualquier acción fuera de la lista blanca se registra y escala.
    """
    incident = db.get(Incident, incident_id)
    if incident is None:
        raise HTTPException(status_code=404, detail="incident_not_found")
    if incident.status != OPEN:
        raise HTTPException(status_code=409, detail="incident_not_open")
    service = db.get(Service, incident.service_id)
    if service is None:  # protección de integridad ante una base dañada
        raise HTTPException(status_code=409, detail="incident_service_not_found")

    attempt = RemediationAttempt(
        incident_id=incident.id,
        action=payload.action,
        status="started",
        reason="requested",
    )
    db.add(attempt)
    db.flush()

    try:
        execute_remediation(payload.action, settings.site_control_url, settings.lab_control_token)
    except RemediationError as exc:
        attempt.status = "escalated"
        attempt.reason = str(exc)
        attempt.finished_at = utc_now()
        incident.status = ESCALATED
        db.add(
            AuditEvent(
                event_type="incident_escalated",
                component="remediation",
                result="not_executed",
                detail=f"incident={incident.id}; reason={attempt.reason}",
            )
        )
        db.commit()
        return {
            "incident_id": incident.id,
            "attempt_id": attempt.id,
            "status": incident.status,
            "executed": False,
            "reason": attempt.reason,
        }

    observation = persist_revalidation(db, service)
    attempt.finished_at = utc_now()
    attempt.revalidation_observation_id = observation.id
    incident.last_observation_id = observation.id
    if observation.status == "healthy":
        attempt.status = "executed"
        attempt.reason = "revalidated_healthy"
        incident.status = RESOLVED
        incident.closed_at = utc_now()
        result = "resolved"
        event_type = "remediation_succeeded"
    else:
        attempt.status = "escalated"
        attempt.reason = f"revalidation_{observation.status}"
        incident.status = ESCALATED
        result = "escalated"
        event_type = "incident_escalated"
    db.add(
        AuditEvent(
            event_type=event_type,
            component="remediation",
            result=result,
            detail=f"incident={incident.id}; attempt={attempt.id}; observation={observation.id}",
        )
    )
    db.commit()
    return {
        "incident_id": incident.id,
        "attempt_id": attempt.id,
        "status": incident.status,
        "executed": attempt.status == "executed",
        "revalidation_observation_id": observation.id,
        "reason": attempt.reason,
    }


@app.get("/api/v1/incidents/{incident_id}/remediations", tags=["remediation"])
def list_remediation_attempts(incident_id: int, db: Session = Depends(get_db)) -> list[dict[str, object]]:
    if db.get(Incident, incident_id) is None:
        raise HTTPException(status_code=404, detail="incident_not_found")
    attempts = db.scalars(
        select(RemediationAttempt).where(RemediationAttempt.incident_id == incident_id).order_by(RemediationAttempt.id)
    )
    return [
        {
            "id": item.id,
            "action": item.action,
            "status": item.status,
            "reason": item.reason,
            "started_at": item.started_at,
            "finished_at": item.finished_at,
            "revalidation_observation_id": item.revalidation_observation_id,
        }
        for item in attempts
    ]
