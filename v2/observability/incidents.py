"""Ciclo mínimo de incidentes trazado al flujo de DOC-03."""

from __future__ import annotations

from .monitor import ObservationResult


OPEN = "open"
RESOLVED = "resolved"
ESCALATED = "escalated"


def severity_for(result: ObservationResult) -> str:
    if result.status in {"timeout", "network_error"}:
        return "high"
    if result.status == "http_error" and (result.http_status or 0) >= 500:
        return "high"
    return "medium"
