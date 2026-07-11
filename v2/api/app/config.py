"""Configuración externa validada sin exponer secretos."""

from __future__ import annotations

from dataclasses import dataclass
import os


class ConfigurationError(RuntimeError):
    """Configuración ausente o insegura."""


def _required(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise ConfigurationError(f"Falta la variable requerida: {name}")
    return value


def _positive_int(name: str, default: int) -> int:
    raw = os.getenv(name, str(default)).strip()
    try:
        value = int(raw)
    except ValueError as exc:
        raise ConfigurationError(f"{name} debe ser un entero") from exc
    if value < 1:
        raise ConfigurationError(f"{name} debe ser mayor que cero")
    return value


@dataclass(frozen=True)
class Settings:
    app_env: str
    log_level: str
    api_write_key: str
    database_url: str
    cors_allowed_origins: tuple[str, ...]

    @classmethod
    def from_env(cls) -> "Settings":
        app_env = os.getenv("APP_ENV", "production").strip().lower()
        log_level = os.getenv("LOG_LEVEL", "INFO").strip().upper()
        if log_level not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
            raise ConfigurationError("LOG_LEVEL no es válido")

        api_write_key = _required("API_WRITE_KEY")
        if app_env != "test" and len(api_write_key) < 32:
            raise ConfigurationError("API_WRITE_KEY debe tener al menos 32 caracteres")

        explicit_url = os.getenv("DATABASE_URL", "").strip()
        if explicit_url:
            if app_env != "test" and not explicit_url.startswith("mysql+pymysql://"):
                raise ConfigurationError("DATABASE_URL productiva debe usar mysql+pymysql")
            database_url = explicit_url
        else:
            host = os.getenv("MYSQL_HOST", "mysql").strip()
            port = _positive_int("MYSQL_PORT", 3306)
            database = os.getenv("MYSQL_DATABASE", "observabilidad_v2").strip()
            user = _required("MYSQL_USER")
            password = _required("MYSQL_PASSWORD")
            from sqlalchemy import URL

            database_url = URL.create(
                "mysql+pymysql",
                username=user,
                password=password,
                host=host,
                port=port,
                database=database,
                query={"charset": "utf8mb4"},
            ).render_as_string(hide_password=False)

        raw_origins = os.getenv(
            "CORS_ALLOWED_ORIGINS",
            "http://127.0.0.1:5500,http://localhost:5500",
        )
        origins = tuple(x.strip() for x in raw_origins.split(",") if x.strip())
        if not origins or any(origin == "*" for origin in origins):
            raise ConfigurationError("CORS_ALLOWED_ORIGINS debe contener orígenes explícitos")
        return cls(app_env, log_level, api_write_key, database_url, origins)
