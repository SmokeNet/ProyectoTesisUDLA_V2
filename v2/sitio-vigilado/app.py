"""Sitio vigilado V2: objetivo interno con degradación/restauración de laboratorio."""

from __future__ import annotations

import os
import secrets

from fastapi import Depends, FastAPI, Header, HTTPException


app = FastAPI(title="Sitio vigilado V2", docs_url=None, redoc_url=None)
state = {"mode": "healthy"}
control_token = os.getenv("LAB_CONTROL_TOKEN", "")
if len(control_token) < 32:
    raise RuntimeError("LAB_CONTROL_TOKEN debe tener al menos 32 caracteres")


def require_control_key(x_lab_control_key: str | None = Header(default=None)) -> None:
    if x_lab_control_key is None or not secrets.compare_digest(x_lab_control_key, control_token):
        raise HTTPException(status_code=401, detail="invalid_control_key")


@app.get("/")
def homepage():
    if state["mode"] == "healthy":
        return {"service": "sitio-vigilado-v2", "state": "OPERATIVO", "source": "controlled_lab"}
    return {"service": "sitio-vigilado-v2", "state": "DEGRADADO", "source": "controlled_lab"}


@app.get("/health.html")
def health():
    return {"status": "ok"}


@app.post("/control/degrade", dependencies=[Depends(require_control_key)])
def degrade():
    state["mode"] = "degraded"
    return {"state": "DEGRADADO"}


@app.post("/control/restore", dependencies=[Depends(require_control_key)])
def restore():
    state["mode"] = "healthy"
    return {"state": "OPERATIVO"}
