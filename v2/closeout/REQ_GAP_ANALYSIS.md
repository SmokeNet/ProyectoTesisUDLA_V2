# REQ Gap Analysis — V2

Fuente: AUD-012 y BACKLOG_V2. Documento generado; no modifica DOC-02 ni DOC-03.

## Cobertura actual

- En desarrollo: 6
- No iniciado: 38
- Validado: 17
- REQ validados con evidencia identificada: 17 (REQ-F-001, REQ-F-002, REQ-F-004, REQ-F-005, REQ-F-006, REQ-F-007, REQ-F-008, REQ-F-011, REQ-F-012, REQ-F-013, REQ-F-014, REQ-F-016, REQ-F-017, REQ-F-021, REQ-MANT-003, REQ-NF-002, REQ-NF-009).

## Camino crítico

1. E2E reproducible y reconstrucción limpia.
2. Persistencia, evidencia verificable y catálogo API.
3. Controles defensivos de laboratorio y ejecución periódica.
4. Métricas basadas en campaña real, continuidad limitada y validación de respaldo.

## Requisitos de prioridad alta aún no validados

- REQ-F-009 — Persistencia histórica de observaciones: Persistencia SQL diseñada e implementada; MySQL Docker pendiente.
- REQ-F-010 — Persistencia de acciones y resultados posteriores: Pendiente de vertical slice trazado.
- REQ-F-015 — Generación de evidencias verificables: Pendiente de vertical slice trazado.
- REQ-F-018 — API de consulta de observaciones e incidentes: Pendiente de vertical slice trazado.
- REQ-F-019 — API de acciones y evidencias: Pendiente de vertical slice trazado.
- REQ-MANT-001 — Documentación técnica y operacional: Pendiente de vertical slice trazado.
- REQ-MANT-002 — Versionamiento y control de cambios: Pendiente de vertical slice trazado.
- REQ-MANT-004 — Facilidad de actualización modular: Pendiente de vertical slice trazado.
- REQ-MANT-007 — Monitoreo y soporte de estado posterior: Pendiente de vertical slice trazado.
- REQ-MANT-009 — Promoción controlada de componentes legacy: Pendiente de vertical slice trazado.
- REQ-MANT-010 — Procedimiento de demostración end-to-end: Pendiente de vertical slice trazado.
- REQ-NF-001 — Trazabilidad integral: Pendiente de vertical slice trazado.
- REQ-NF-004 — Coherencia entre documentación, código y evidencias: Pendiente de vertical slice trazado.
- REQ-NF-005 — Evidencia objetiva y verificable: Pendiente de vertical slice trazado.
- REQ-NF-006 — Limitación explícita de alcance: Pendiente de vertical slice trazado.
- REQ-NF-007 — Evaluabilidad por criterios de aceptación: Pendiente de vertical slice trazado.
- REQ-NF-010 — Calidad y consistencia temporal de datos: Pendiente de vertical slice trazado.
- REQ-SEC-001 — Ejecución en entorno controlado: Pendiente de vertical slice trazado.
- REQ-SEC-002 — Prohibición de acciones destructivas: Pendiente de vertical slice trazado.
- REQ-SEC-004 — Escalamiento seguro ante incertidumbre: Pendiente de vertical slice trazado.
- REQ-SEC-005 — Integridad de evidencias: Pendiente de vertical slice trazado.
- REQ-SEC-006 — Control de capacidades defensivas no demostradas: Pendiente de vertical slice trazado.
- REQ-SEC-007 — Comunicación honesta de límites defensivos: Pendiente de vertical slice trazado.
- REQ-SEC-008 — Protección de credenciales y secretos: Secretos fuera de Git y variables obligatorias implementadas.
- REQ-SEC-009 — Validación segura de solicitudes y errores: Validación de configuración y errores normalizados iniciada.

## Intervención humana

- Rocketbot visual requiere ejecución humana y captura real.
- No se ejecutará push ni fusión a main hasta completar la auditoría final y la reconstrucción limpia.
