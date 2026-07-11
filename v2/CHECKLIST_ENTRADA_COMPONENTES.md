# Checklist de entrada de componentes a V2

Estado del Vertical Slice 1 al 10-07-2026.

| Criterio | Resultado comprobado | Estado |
|---|---|---|
| Requisito | Núcleo trazado a REQ-F-008/009/017, REQ-NF-002/003/009, REQ-SEC-008/009/010 y REQ-MANT-003/006. | Cumplido |
| Diseño | Componentes y contratos derivados de DOC-03 v1.1. | Cumplido |
| Implementación | API, esquema, sitio y Compose creados en `v2/`. | Cumplido parcial |
| Prueba | Cinco pruebas locales aprobadas; Docker/MySQL pendientes. | Parcial |
| Evidencia | EVD-013 parcial; EVD-042 y EVD-050 unitarias; manifiesto válido. | Parcial |
| Documentación | README y OPERACION actualizados con límites reales. | Cumplido parcial |
| Trazabilidad | BACKLOG_V2 contiene 61 requisitos y estado real. | Cumplido |
| Seguridad | Secretos fuera de Git, CORS explícito, MySQL no expuesto y contenedores endurecidos. | Pendiente de Docker |
| Revalidación | Readiness consulta realmente la base aislada. | Cumplido local |
| Escalamiento | No corresponde al Vertical Slice 1. | Pendiente de slice 5 |

## Decisión

El núcleo puede permanecer en V2 como implementación en desarrollo. No se promueve todavía a baseline funcional porque Docker Desktop, MySQL real, health checks de contenedor y persistencia del volumen no han sido ejecutados.
