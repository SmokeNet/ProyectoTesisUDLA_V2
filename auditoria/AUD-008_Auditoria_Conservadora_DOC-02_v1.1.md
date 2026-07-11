# AUD-008 — Auditoría conservadora de DOC-02 v1.1

Fecha: 10-07-2026

Documento auditado: DOC-02 — Especificación de Requerimientos_v1.1.docx

## Alcance

Auditoría de flujo lógico, dependencias, clasificación, granularidad, cohesión, terminología, verificabilidad y trazabilidad. Se aplicaron únicamente correcciones objetivas de orden editorial y consistencia visible; no se modificaron identificadores, fichas, criterios de aceptación, componentes, pruebas, evidencias ni baseline.

## Hallazgo y corrección aplicada

| ID | Severidad | Hallazgo | Corrección conservadora | Impacto |
|---|---|---|---|---|
| AUD08-01 | Medio | Los requisitos funcionales estaban ordenados por incorporación histórica y no por flujo operacional. | Reordenamiento físico de grupos completos (título, caption, tabla y fuente) según Observación → Detección → Registro → Remediación → Revalidación → Escalamiento → Evidencia → API → Dashboard → Operación. | No se alteraron IDs ni campos; captions e índice de tablas se renumeraron automáticamente por orden real. |
| AUD08-02 | Bajo | Algunos títulos visibles conservaban nombres previos a la descomposición v1.1. | Se alineó el título visible con el campo Nombre de la ficha correspondiente. | Mejora editorial; sin cambio semántico. |

## Resultado de auditoría

- Crítico: 0.
- Alto: 0.
- Medio: 0 pendientes tras la corrección.
- Bajo: 0 pendientes.
- Mejora: la aprobación de una nueva Requirements Baseline sigue condicionada al control de cambio de DOC-03, conforme a AUD-007.

## Validación de coherencia

- Flujo funcional: cubierto en orden natural desde configuración y observación hasta operación.
- Dependencias: detección ocurre después de observación; registro precede a respuesta; revalidación sigue a remediación; evidencia se produce sobre ejecuciones; API y dashboard aparecen después de los datos que exponen.
- Clasificación: se preservan las familias REQ-F, REQ-NF, REQ-SEC y REQ-MANT; REQ-F-009 y REQ-F-010 conservan su registro histórico y sus reemplazos REQ-MANT-009/010 siguen vigentes.
- Trazabilidad: sin cambios en códigos REQ, TEST, EVD, componentes, DOC-03 ni matrices.

## Conclusión

DOC-02 v1.1 conserva formato, estructura, estilos, IDs, tablas y contenido técnico. El orden funcional queda alineado con el flujo operacional oficial sin introducir funcionalidades ni eliminar información existente.
