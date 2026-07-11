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
from .models import AuditEvent, Observation, Service
from observability.monitor import observe
from observability.rules import classify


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


def get_db():
    with SessionLocal() as session:
        yield session


def require_write_key(x_api_key: str | None = Header(default=None)) -> None:
    import secrets

    if x_api_key is None or not secrets.compare_digest(x_api_key, settings.api_write_key):
        raise HTTPException(status_code=401, detail="invalid_write_key")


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
