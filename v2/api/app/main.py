"""API V2: liveness, readiness y estado consolidado."""

from contextlib import asynccontextmanager
from datetime import datetime, timezone
import logging

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError

from .config import ConfigurationError, Settings
from .database import build_engine, check_database, initialize_schema
from .logging_config import configure_logging


settings = Settings.from_env()
configure_logging(settings.log_level)
logger = logging.getLogger("v2.api")
engine = build_engine(settings)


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
