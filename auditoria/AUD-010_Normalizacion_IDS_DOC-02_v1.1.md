# AUD-010 — Auditoría de normalización de identificadores DOC-02

**Documento auditado:** DOC-02 — Especificación de Requerimientos_v1.1.docx  
**Fecha:** 10-07-2026  
**Alcance:** normalización de identificadores REQ, orden funcional, referencias estructurales, leyendas de tablas e índice de tablas.  
**Criterio:** no se modificó el contenido técnico de las fichas; únicamente se corrigieron identificadores, referencias y estructura editorial derivada.

## Resultado ejecutivo

La auditoría queda cerrada con **CRÍTICOS = 0, ALTOS = 0 y MEDIOS = 0**. El DOC-02 conserva el formato institucional, utiliza `Estilo1` en sus tablas y mantiene la trazabilidad mediante una matriz de equivalencia incorporada al propio documento.

## Normalización aplicada

- Reordenamiento funcional según el flujo aprobado: administración/ejecución → observación → captura → detección → ciclo de incidentes → registro → remediación → revalidación → evidencias, continuidad y demo.
- Numeración funcional continua `REQ-F-001` a `REQ-F-024`.
- Numeración no funcional conservada `REQ-NF-001` a `REQ-NF-012`.
- Numeración de seguridad conservada `REQ-SEC-001` a `REQ-SEC-010`.
- Numeración de mantención conservada `REQ-MANT-001` a `REQ-MANT-015`.
- Las fichas históricas de los antiguos `REQ-F-009` y `REQ-F-010` se mantienen como registros `Histórico — REQ-F-009/010` y su equivalencia vigente es `REQ-MANT-009/010`.
- La matriz **Matriz de equivalencia de identificadores REQ** queda incorporada en DOC-02 como última tabla.
- Se eliminaron únicamente dos leyendas duplicadas que precedían a las fichas históricas; las dos tablas históricas y su contenido permanecen.
- Se corrigieron las leyendas del índice de tablas y se actualizaron los números de página mediante Word.

## Mapa de equivalencia funcional

| Identificador anterior | Identificador vigente | Tratamiento |
|---|---|---|
| REQ-F-012, F-013, F-014 | REQ-F-001, F-002, F-003 | Renumeración por flujo |
| REQ-F-001, F-015, F-002 | REQ-F-004, F-005, F-006 | Renumeración por flujo |
| REQ-F-016, F-003, F-017, F-018 | REQ-F-007, F-008, F-009, F-010 | Renumeración por flujo |
| REQ-F-007, F-025, F-008, F-026 | REQ-F-011, F-012, F-013, F-014 | Renumeración por flujo |
| REQ-F-006, F-004, F-019, F-020 | REQ-F-015, F-016, F-017, F-018 | Renumeración por flujo |
| REQ-F-021, F-022, F-005, F-023, F-024, F-011 | REQ-F-019…F-024 | Renumeración por flujo |
| REQ-F-009 (histórico) | REQ-MANT-009 | Reclasificación histórica trazada |
| REQ-F-010 (histórico) | REQ-MANT-010 | Reclasificación histórica trazada |
| REQ-NF-001…012, REQ-SEC-001…010, REQ-MANT-001…015 | Mismo identificador | Sin cambio |

El detalle completo, con nombre y tratamiento por fila, está en la matriz de equivalencia incluida en DOC-02.

## Verificaciones estructurales

- 88 tablas presentes; todas con estilo `Estilo1`.
- 88 leyendas `EstiloTabla`, numeradas consecutivamente de `Tabla 1` a `Tabla 88`.
- 61 fichas activas únicas: 24 funcionales, 12 no funcionales, 10 de seguridad y 15 de mantención.
- 2 tablas históricas explícitas, fuera del conjunto activo.
- 61 encabezados de requisitos activos, uno por identificador; sin duplicados.
- No existen identificadores activos `REQ-F-025` ni `REQ-F-026`; solo aparecen en la matriz de equivalencia como identificadores anteriores.
- El índice de tablas mantiene entradas coherentes para las tablas históricas y para `REQ-MANT-009/010` oficiales.
- El paquete DOCX es válido (`testzip` sin errores) y conserva el campo de página en la cabecera.

## Hallazgos y cierre

| Severidad | Hallazgo | Estado |
|---|---|---|
| Crítico | No se detectaron inconsistencias que impidan usar DOC-02 como SSOT. | Cerrado |
| Alto | No se detectaron identificadores activos duplicados, faltantes o fuera de secuencia. | Cerrado |
| Medio | Se detectaron leyendas duplicadas para fichas históricas durante la revisión. | Corregido |
| Bajo | La actualización visual final depende del motor Word disponible; se actualizaron campos de índice y páginas mediante Word COM. | Controlado |

## Limitación de verificación visual

La representación PNG/PDF automática no pudo ejecutarse porque el entorno no dispone de LibreOffice/`soffice`. La validación se completó mediante inspección OOXML, `python-docx`, verificación ZIP, estilos, leyendas, campos de cabecera y actualización de índices con Word.

## Conclusión

DOC-02 queda **normalizado y apto para continuar con la línea base de requisitos**, sin alteración del formato institucional ni de la semántica técnica de los requisitos. La trazabilidad histórica se conserva en el documento y en la matriz de equivalencia.
