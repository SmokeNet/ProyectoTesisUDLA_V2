# AUD-007 — Auditoría de ampliación DOC-02

Fecha: 10-07-2026
Estado: Cerrada — propuesta v1.1 recomendada para revisión de baseline
Documento fuente: DOC-02 v1.0 (baseline aprobada)
Documento evaluado: DOC-02 v1.1 (borrador controlado)

## Diagnóstico previo

| Familia | Antes | Propuesta v1.1 | Variación |
|---|---:|---:|---:|
| REQ-F | 11 | 24 | +13 |
| REQ-NF | 8 | 12 | +4 |
| REQ-SEC | 7 | 10 | +3 |
| REQ-MANT | 8 | 15 | +7 |
| **Total** | **34** | **61** | **+27** |

Los vacíos demostrables corresponden a configuración validada, perfiles y ejecuciones de observación, ciclo de incidentes, persistencia granular, contratos API, dashboard detallado, revalidación, alerta interna, gobierno de métricas, secretos y operación extensible. El riesgo de sobredimensionamiento se controla porque cada incorporación mantiene componente, TEST, EVD, fuente y estado condicionado.

## Decisión por requisito existente

| Requisito anterior | Decisión | Requisito nuevo o reemplazo | Justificación / impacto |
|---|---|---|---|
| REQ-F-001 | Conservar con mejora de redacción | REQ-F-001 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-F-002 | Conservar con mejora de redacción | REQ-F-002 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-F-003 | Dividir | REQ-F-003, REQ-F-017, REQ-F-018 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-F-004 | Dividir | REQ-F-004, REQ-F-019 a REQ-F-022 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-F-005 | Dividir | REQ-F-005, REQ-F-023, REQ-F-024 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-F-006 | Conservar con mejora de redacción | REQ-F-006 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-F-007 | Dividir | REQ-F-007, REQ-F-025 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-F-008 | Dividir | REQ-F-008, REQ-F-026 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-F-009 | Reclasificar | REQ-MANT-009 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-F-010 | Reclasificar | REQ-MANT-010 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-F-011 | Conservar con mejora de redacción | REQ-F-011 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-NF-001 | Conservar con mejora de estado/redacción | REQ-NF-001 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-NF-002 | Conservar con mejora de estado/redacción | REQ-NF-002 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-NF-003 | Conservar con mejora de estado/redacción | REQ-NF-003 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-NF-004 | Conservar con mejora de estado/redacción | REQ-NF-004 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-NF-005 | Conservar con mejora de estado/redacción | REQ-NF-005 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-NF-006 | Conservar con mejora de estado/redacción | REQ-NF-006 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-NF-007 | Conservar con mejora de estado/redacción | REQ-NF-007 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-NF-008 | Conservar con mejora de estado/redacción | REQ-NF-008 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-SEC-001 | Conservar con mejora de estado/redacción | REQ-SEC-001 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-SEC-002 | Conservar con mejora de estado/redacción | REQ-SEC-002 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-SEC-003 | Conservar con mejora de estado/redacción | REQ-SEC-003 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-SEC-004 | Conservar con mejora de estado/redacción | REQ-SEC-004 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-SEC-005 | Conservar con mejora de estado/redacción | REQ-SEC-005 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-SEC-006 | Conservar con mejora de estado/redacción | REQ-SEC-006 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-SEC-007 | Conservar con mejora de estado/redacción | REQ-SEC-007 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-MANT-001 | Conservar con mejora de estado/redacción | REQ-MANT-001 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-MANT-002 | Conservar con mejora de estado/redacción | REQ-MANT-002 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-MANT-003 | Conservar con mejora de estado/redacción | REQ-MANT-003 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-MANT-004 | Conservar con mejora de estado/redacción | REQ-MANT-004 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-MANT-005 | Conservar con mejora de estado/redacción | REQ-MANT-005 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-MANT-006 | Conservar con mejora de estado/redacción | REQ-MANT-006 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-MANT-007 | Conservar con mejora de estado/redacción | REQ-MANT-007 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |
| REQ-MANT-008 | Conservar con mejora de estado/redacción | REQ-MANT-008 | Se preserva trazabilidad; la separación responde a criterios de aceptación, componente o prueba distintos. |

## Vacíos y duplicidades

- Vacíos incorporados: granularidad de observación, ciclo de incidente, persistencia, API, dashboard, revalidación, notificación interna, configuración, métricas condicionadas, secretos, entradas, retención, migración y extensibilidad.
- Duplicidades críticas: 0. Los solapamientos de API, dashboard, persistencia y respuesta fueron descompuestos, no duplicados.
- Requisitos divididos: REQ-F-003, REQ-F-004, REQ-F-005, REQ-F-007 y REQ-F-008.
- Requisitos reclasificados: REQ-F-009 → REQ-MANT-009; REQ-F-010 → REQ-MANT-010.

## Hallazgos

| Severidad | Cantidad | Resultado |
|---|---:|---|
| Crítico | 0 | Sin hallazgos. |
| Alto | 0 | Sin hallazgos. |
| Medio | 1 | DOC-03 v1.0 requiere control de cambio si DOC-02 v1.1 se aprueba como nueva baseline. |
| Bajo | 0 | Sin hallazgos. |
| Mejora | 1 | DOC-04 deberá materializar TEST-035 a TEST-061 tras la aprobación. |

## Validación de trazabilidad

- Registro maestro: 61 requisitos activos propuestos; todos con componente, diseño, TEST, EVD, estado y baseline aplicable.
- Capacidades legacy y sensibles mantienen estado condicionado; no se declaran implementadas.
- DOC-02 v1.0 no fue sobrescrita.

## Recomendación final

Aprobar con observaciones: la propuesta v1.1 está completa y no presenta críticos ni altos, pero no debe congelarse como nueva Requirements Baseline hasta actualizar DOC-03 mediante control de cambio y aprobar la gobernanza correspondiente.
