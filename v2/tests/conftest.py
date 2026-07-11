from __future__ import annotations

import os


os.environ.setdefault("APP_ENV", "test")
os.environ.setdefault("API_WRITE_KEY", "test-key")
os.environ.setdefault("LAB_CONTROL_TOKEN", "test-lab-control-key")
os.environ.setdefault("DATABASE_URL", "sqlite+pysqlite:///:memory:")
os.environ.setdefault("CORS_ALLOWED_ORIGINS", "http://localhost:5500")
