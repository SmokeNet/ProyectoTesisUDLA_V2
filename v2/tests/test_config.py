from __future__ import annotations

import pytest

from api.app.config import ConfigurationError, Settings


def test_configuration_accepts_isolated_test_database(monkeypatch):
    monkeypatch.setenv("APP_ENV", "test")
    monkeypatch.setenv("API_WRITE_KEY", "test-key")
    monkeypatch.setenv("LAB_CONTROL_TOKEN", "test-lab-control-key")
    monkeypatch.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")
    monkeypatch.setenv("CORS_ALLOWED_ORIGINS", "http://localhost:5500")
    settings = Settings.from_env()
    assert settings.app_env == "test"
    assert settings.database_url.startswith("sqlite")


def test_production_rejects_short_write_key(monkeypatch):
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("API_WRITE_KEY", "short")
    monkeypatch.setenv("LAB_CONTROL_TOKEN", "test-lab-control-key-with-more-than-32")
    monkeypatch.setenv("DATABASE_URL", "mysql+pymysql://u:p@mysql/db")
    monkeypatch.setenv("CORS_ALLOWED_ORIGINS", "http://localhost:5500")
    with pytest.raises(ConfigurationError, match="32 caracteres"):
        Settings.from_env()


def test_cors_wildcard_is_rejected(monkeypatch):
    monkeypatch.setenv("APP_ENV", "test")
    monkeypatch.setenv("API_WRITE_KEY", "test-key")
    monkeypatch.setenv("LAB_CONTROL_TOKEN", "test-lab-control-key")
    monkeypatch.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")
    monkeypatch.setenv("CORS_ALLOWED_ORIGINS", "*")
    with pytest.raises(ConfigurationError, match="orígenes explícitos"):
        Settings.from_env()
