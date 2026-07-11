"""Reglas auditables de clasificación operacional."""

from __future__ import annotations

from .monitor import ObservationResult


def classify(result: ObservationResult) -> str:
    if result.status == "healthy":
        return "observation_healthy"
    if result.status == "content_mismatch":
        return "content_mismatch"
    if result.status == "timeout":
        return "timeout"
    if result.status == "http_error":
        return "http_error"
    return "network_error"
