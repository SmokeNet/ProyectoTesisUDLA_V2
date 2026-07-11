"""Motor SQLAlchemy y comprobación real de persistencia."""

from sqlalchemy import create_engine, inspect, text
from sqlalchemy.engine import Engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy.pool import StaticPool

from .config import Settings


class Base(DeclarativeBase):
    pass


def build_engine(settings: Settings) -> Engine:
    kwargs = {"pool_pre_ping": True}
    if settings.database_url.startswith("sqlite"):
        kwargs["connect_args"] = {"check_same_thread": False}
        if ":memory:" in settings.database_url:
            kwargs["poolclass"] = StaticPool
    return create_engine(settings.database_url, **kwargs)


def check_database(engine: Engine) -> None:
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))


def initialize_schema(engine: Engine) -> None:
    from . import models  # noqa: F401

    Base.metadata.create_all(engine)
    inspector = inspect(engine)
    if "services" not in inspector.get_table_names():
        return
    existing = {column["name"] for column in inspector.get_columns("services")}
    migrations = {
        "expected_text": "VARCHAR(500) NULL",
        "timeout_ms": "INTEGER NOT NULL DEFAULT 5000",
    }
    with engine.begin() as connection:
        for column, definition in migrations.items():
            if column not in existing:
                connection.execute(text(f"ALTER TABLE services ADD COLUMN {column} {definition}"))


def session_factory(engine: Engine):
    return sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)
