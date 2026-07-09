# AUD-005 — Auditoría integral del DOC-02 Especificación de Requisitos

Estado: Cerrada
Fecha: 2026-07-09
Documento auditado de entrada: `DOC-02 — Especificación de Requisitos_v0.1.docx`
Documento aprobado de salida: `DOC-02 — Especificación de Requisitos_v1.0.docx`
Acta asociada: `REG-001 — Acta de Aprobación DOC-02 Requirements Baseline_v0.1.docx`

## 1. Alcance de auditoría

La auditoría revisó el DOC-02 desde una perspectiva de ingeniería de software antes de iniciar DOC-03. Se verificó:

- consistencia con BP-001, BL-001, DOC-000, DOC-00, DOC-01 y EST-001;
- consistencia con el estado real del repositorio;
- duplicidad o contradicción entre requisitos;
- cobertura funcional, seguridad, mantenibilidad, observabilidad y auto-remediación;
- trazabilidad entre objetivos, requisitos, componentes, arquitectura futura, pruebas, evidencias, informe y defensa;
- calidad editorial, metodológica, numeración, referencias cruzadas, terminología, nomenclatura, baseline, SSOT y estado documental.

## 2. Resultado inicial

| Severidad | Cantidad inicial | Hallazgo |
|---|---:|---|
| Crítico | 0 | No se detectaron bloqueos críticos. |
| Alto | 1 | DOC-02 v0.1 aún no estaba aprobado ni congelado formalmente como línea base. |
| Medio | 2 | REQ-F-011 tenía redacción permisiva; el índice de contenidos existía pero no estaba poblado. |
| Bajo | 0 | No se registraron hallazgos bajos. |
| Mejora | 0 | No se registraron mejoras no bloqueantes iniciales. |

## 3. Correcciones aplicadas

| ID | Severidad | Corrección |
|---|---|---|
| AUD-005-H01 | Alto | Se generó `DOC-02 v1.0`, actualizado a estado `Aprobado — Línea Base de Requisitos (Requirements Baseline)`. |
| AUD-005-M01 | Medio | Se corrigió REQ-F-011 para usar redacción verificable sin agregar un nuevo requisito ni ampliar alcance. |
| AUD-005-M02 | Medio | Se pobló el índice de contenidos del DOC-02. |
| AUD-005-R01 | Registro | Se generó `REG-001` como acta formal de aprobación y congelamiento del DOC-02. |

No se agregaron nuevos requisitos. La cantidad final se mantiene en 34 requisitos.

## 4. Resultado final

| Severidad | Cantidad final | Condición |
|---|---:|---|
| Crítico | 0 | Cumple condición de apertura de DOC-03. |
| Alto | 0 | Cumple condición de apertura de DOC-03. |
| Medio | 0 | Hallazgos medios corregidos. |
| Bajo | 0 | Sin observaciones bajas. |
| Mejora | 1 | Se registra que no existen omisiones críticas demostrables y no se agregan requisitos. |

## 5. Validaciones de ingeniería

| Control | Resultado |
|---|---|
| Requisitos totales | 34 |
| REQ-F | 11 |
| REQ-NF | 8 |
| REQ-SEC | 7 |
| REQ-MANT | 8 |
| Duplicados | 0 |
| Nomenclatura obsoleta `REQ-MAN` | No detectada |
| Campos mínimos por requisito | Completos |
| Matrices obligatorias | Presentes |
| DOC-03 derivado de REQ aprobados | Verificado |
| Requisitos en DOC-03 no existentes en DOC-02 | 0 |
| Formato BP-001 | Sin incidencias estructurales |

## 6. Hashes de cierre

| Artefacto | SHA-256 |
|---|---|
| DOC-02 v1.0 | `16986aaf19893092fb5e180261a1857695988296495b7cd3270de83604bdc72f` |
| REG-001 v0.1 | `9b0844b56b4e7b01a7de4179ad3edd45ca19ee15789d692c74fbe4648dfc59bc` |
| DOC-03 v0.1 | `bc66a4958325cf2eaaf4251a07985be6869de2aa776eafe75f02b4bea04bf837` |

## 7. Decisión

DOC-02 v1.0 queda aprobado y congelado como Línea Base de Requisitos (Requirements Baseline) para el resto del proyecto.

A partir de esta auditoría, DOC-03 puede iniciarse únicamente con componentes, vistas, decisiones y tecnologías trazadas a requisitos aprobados en DOC-02 v1.0.

## 8. Riesgos o pendientes no bloqueantes

- DOC-000 podrá actualizarse en una versión futura para reflejar que DOC-02 ya fue emitido y aprobado, pero no se modifica en esta acción porque los documentos rectores fueron declarados consolidados.
- La revisión académica formal del profesor guía puede registrarse posteriormente mediante nueva acta o registro REG.
- La validación visual DOCX mediante render PNG depende de LibreOffice/`soffice`, que no está disponible en el entorno actual.
