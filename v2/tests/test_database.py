from pathlib import Path

from sqlalchemy import select

from api.app.config import Settings
from api.app.database import build_engine, initialize_schema, session_factory
from api.app.models import AuditEvent, Service


def test_schema_and_persistence_survive_engine_restart(tmp_path: Path):
    database_file = tmp_path / "slice1.sqlite3"
    settings = Settings(
        app_env="test",
        log_level="INFO",
        api_write_key="test-key",
        database_url=f"sqlite+pysqlite:///{database_file.as_posix()}",
        cors_allowed_origins=("http://localhost:5500",),
        site_control_url="http://site.test/control/restore",
        lab_control_token="test-lab-control-key",
    )
    engine = build_engine(settings)
    initialize_schema(engine)
    session = session_factory(engine)
    with session() as db:
        db.add(Service(code="site-v2", name="Sitio V2", target_url="http://sitio-vigilado:8080"))
        db.add(AuditEvent(event_type="schema_test", component="api", result="ok", detail="TEST-005"))
        db.commit()
    engine.dispose()

    restarted = build_engine(settings)
    restarted_session = session_factory(restarted)
    with restarted_session() as db:
        assert db.scalar(select(Service.code)) == "site-v2"
        assert db.scalar(select(AuditEvent.result)) == "ok"
    restarted.dispose()
