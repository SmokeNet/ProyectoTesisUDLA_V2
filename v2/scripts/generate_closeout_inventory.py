"""Genera el inventario de cierre desde AUD-012 sin alterar baselines."""

from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
AUDIT_SOURCE = ROOT / "auditoria" / "AUD-012_inventario_requisitos.csv"
BACKLOG_SOURCE = ROOT / "v2" / "BACKLOG_V2.csv"
CLOSEOUT = ROOT / "v2" / "closeout"
EVIDENCE = ROOT / "v2" / "observability" / "evidence"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def evidence_state(code: str) -> str:
    prefix = code.split(" — ", 1)[0].strip()
    if not prefix:
        return "No identificada"
    return "Disponible" if any(item.name.startswith(f"{prefix}_") or item.name == f"{prefix}.json" for item in EVIDENCE.glob("*.json")) else "Pendiente"


def implementation_state(backlog: dict[str, dict[str, str]], req: str) -> str:
    state = backlog.get(req, {}).get("estado_real", "No iniciado")
    return {
        "Con evidencia": "Validado",
        "En desarrollo": "En desarrollo",
        "No iniciado": "No iniciado",
    }.get(state, state)


def main() -> None:
    CLOSEOUT.mkdir(parents=True, exist_ok=True)
    requirements = read_csv(AUDIT_SOURCE)
    backlog = {item["req"]: item for item in read_csv(BACKLOG_SOURCE)}
    fields = [
        "REQ_ID", "nombre", "categoría", "prioridad", "componente", "estado documental",
        "estado implementación", "archivo o módulo", "TEST", "estado TEST", "EVD", "estado EVD",
        "commit", "observación", "bloqueo", "acción pendiente",
    ]
    output: list[dict[str, str]] = []
    for item in requirements:
        req = item["id"]
        related = backlog.get(req, {})
        state = implementation_state(backlog, req)
        evd = item["evd"]
        evd_status = evidence_state(evd)
        test_state = "Validado" if state == "Validado" and evd_status == "Disponible" else "Pendiente"
        action = "Mantener evidencia y repetir en reconstrucción limpia." if test_state == "Validado" else related.get("nota", "Pendiente de vertical slice trazado.")
        output.append({
            "REQ_ID": req, "nombre": item["nombre"], "categoría": item["categoria"], "prioridad": item["prioridad"],
            "componente": item["componente"], "estado documental": item["estado"],
            "estado implementación": state, "archivo o módulo": item["componente"], "TEST": item["test"],
            "estado TEST": test_state, "EVD": evd, "estado EVD": evd_status,
            "commit": related.get("commit", "pendiente"), "observación": related.get("nota", "Sin evaluación adicional."),
            "bloqueo": "" if state != "No iniciado" else "Vertical slice aún no ejecutado.", "acción pendiente": action,
        })
    with (CLOSEOUT / "REQ_IMPLEMENTATION_STATUS.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(output)

    counts: dict[str, int] = {}
    for item in output:
        counts[item["estado implementación"]] = counts.get(item["estado implementación"], 0) + 1
    validated = [item["REQ_ID"] for item in output if item["estado implementación"] == "Validado"]
    pending_high = [item for item in output if item["prioridad"] == "Alta" and item["estado implementación"] != "Validado"]
    gap = [
        "# REQ Gap Analysis — V2",
        "", "Fuente: AUD-012 y BACKLOG_V2. Documento generado; no modifica DOC-02 ni DOC-03.",
        "", "## Cobertura actual", "",
        *[f"- {state}: {count}" for state, count in sorted(counts.items())],
        f"- REQ validados con evidencia identificada: {len(validated)} ({', '.join(validated) or 'ninguno'}).",
        "", "## Camino crítico", "",
        "1. E2E reproducible y reconstrucción limpia.",
        "2. Persistencia, evidencia verificable y catálogo API.",
        "3. Controles defensivos de laboratorio y ejecución periódica.",
        "4. Métricas basadas en campaña real, continuidad limitada y validación de respaldo.",
        "", "## Requisitos de prioridad alta aún no validados", "",
        *[f"- {item['REQ_ID']} — {item['nombre']}: {item['acción pendiente']}" for item in pending_high],
        "", "## Intervención humana", "",
        "- Rocketbot visual requiere ejecución humana y captura real.",
        "- No se ejecutará push ni fusión a main hasta completar la auditoría final y la reconstrucción limpia.",
    ]
    (CLOSEOUT / "REQ_GAP_ANALYSIS.md").write_text("\n".join(gap) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
