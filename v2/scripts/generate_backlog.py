"""Genera backlog importable desde la matriz normativa DOC-02 v1.2."""

from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "auditoria" / "AUD-012_inventario_requisitos.csv"
TARGET = ROOT / "v2" / "BACKLOG_V2.csv"

IN_PROGRESS = {
    "REQ-F-001": "Perfil monitoreado creado y ejecutado en Docker.",
    "REQ-F-002": "Ejecución manual implementada y probada en Docker.",
    "REQ-F-004": "Monitor sintético HTTP interno implementado y ejecutado.",
    "REQ-F-005": "Resultado estructurado persistido en MySQL.",
    "REQ-F-006": "Reglas operacionales auditables ejecutadas en Docker.",
    "REQ-F-007": "Incidentes deduplicados y cerrados solo con observación saludable.",
    "REQ-F-008": "Observaciones e incidentes persistidos y consultados en MySQL Docker.",
    "REQ-F-011": "Remediación limitada a una lista blanca interna; no usa Docker, SSH ni acciones del anfitrión.",
    "REQ-F-012": "Toda remediación permitida ejecuta una observación de revalidación persistida.",
    "REQ-F-013": "Una acción no permitida o una revalidación fallida escala el incidente sin ejecutar acciones peligrosas.",
    "REQ-F-014": "Los resultados terminales generan bitácora interna remediation_succeeded o incident_escalated.",
    "REQ-F-016": "API de estado y bitácora de solo lectura disponible para integración y dashboard.",
    "REQ-F-021": "Dashboard de solo lectura desplegado en Docker con estado, servicios e incidentes medidos.",
    "REQ-F-009": "Persistencia SQL diseñada e implementada; MySQL Docker pendiente.",
    "REQ-F-017": "Health y estado ejecutados con SQLite aislado; EVD-042; MySQL pendiente.",
    "REQ-NF-002": "Compose validado estáticamente; EVD-013 parcial; Docker Engine pendiente.",
    "REQ-NF-003": "Separación API, sitio, base y redes implementada en el slice 1.",
    "REQ-NF-009": "Configuración válida e inválida probada; EVD-050.",
    "REQ-SEC-008": "Secretos fuera de Git y variables obligatorias implementadas.",
    "REQ-SEC-009": "Validación de configuración y errores normalizados iniciada.",
    "REQ-SEC-010": "MySQL no expuesto y servicios ligados a loopback.",
    "REQ-MANT-003": "Logging inicial implementado; validación Docker pendiente.",
    "REQ-MANT-006": "Comandos reproducibles y estructura operativa iniciados.",
}

WITH_EVIDENCE = {
    "REQ-F-001": "EVD-035",
    "REQ-F-002": "EVD-036",
    "REQ-F-004": "EVD-001",
    "REQ-F-005": "EVD-038",
    "REQ-F-006": "EVD-002",
    "REQ-F-007": "EVD-039",
    "REQ-F-008": "EVD-003",
    "REQ-F-011": "EVD-007",
    "REQ-F-012": "EVD-048",
    "REQ-F-013": "EVD-008",
    "REQ-F-014": "EVD-049",
    "REQ-F-016": "EVD-004",
    "REQ-F-021": "EVD-005",
    "REQ-F-017": "EVD-042",
    "REQ-NF-002": "EVD-013",
    "REQ-NF-009": "EVD-050",
    "REQ-MANT-003": "EVD-029",
}


def main() -> None:
    with SOURCE.open(encoding="utf-8-sig", newline="") as stream:
        requirements = list(csv.DictReader(stream))
    fields = [
        "req",
        "nombre",
        "categoria",
        "prioridad",
        "estado_real",
        "componente",
        "test_previsto",
        "evd_prevista",
        "nota",
        "commit",
    ]
    with TARGET.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for item in requirements:
            req = item["id"]
            writer.writerow(
                {
                    "req": req,
                    "nombre": item["nombre"],
                    "categoria": item["categoria"],
                    "prioridad": item["prioridad"],
                    "estado_real": (
                        "Con evidencia"
                        if req in WITH_EVIDENCE
                        else "En desarrollo"
                        if req in IN_PROGRESS
                        else "No iniciado"
                    ),
                    "componente": item["componente"],
                    "test_previsto": item["test"],
                    "evd_prevista": item["evd"],
                    "nota": (
                        f"{IN_PROGRESS[req]} Evidencia: {WITH_EVIDENCE[req]}."
                        if req in WITH_EVIDENCE
                        else IN_PROGRESS.get(req, "Pendiente de vertical slice trazado.")
                    ),
                    "commit": "pendiente",
                }
            )


if __name__ == "__main__":
    main()
