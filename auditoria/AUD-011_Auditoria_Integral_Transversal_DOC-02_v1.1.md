# AUD-011 — Auditoría integral, granular y transversal de DOC-02 v1.1

**Documento auditado:** DOC-02 — Especificación de Requerimientos v1.1  
**Fecha:** 10-07-2026  
**Alcance:** control documental, 88 tablas, 61 requisitos activos, dependencias, clasificación, trazabilidad, DOC-03 v1.0, repositorio V2, TEST/EVD y OOXML.

## 1. Estado documental de entrada

- DOC-02 v1.1 existe y declara **Borrador controlado — Propuesta de ampliación de Requirements Baseline**.
- DOC-02 v1.0 permanece como baseline aprobada mediante REG-001; no se sobrescribe.
- DOC-000 v0.7 registra correctamente v1.1 como propuesta pendiente de cambio arquitectónico.
- DOC-03 v1.0 está aprobado como baseline arquitectónica de control interno, pero fue derivado de DOC-02 v1.0.
- BL-001 v0.2 continúa en revisión; no existe baseline funcional V2.
- El repositorio `v2/` contiene solo estructura y `.gitkeep`; no hay implementación funcional, TEST ejecutados ni EVD generadas.

## 2. Resultado estructural y OOXML

| Control | Resultado |
|---|---|
| Tablas | 88 |
| Estilo de tablas | 88/88 usan `Estilo1` |
| Leyendas | 88/88, consecutivas `Tabla 1`…`Tabla 88` |
| IDs activos | 61 únicos: F=24, NF=12, SEC=10, MANT=15 |
| Registros históricos | 2: `Histórico — REQ-F-009` y `Histórico — REQ-F-010` |
| Encabezado de página | Campo `PAGE` presente |
| Paquete DOCX | ZIP/OOXML válido, sin errores `testzip` |
| Numeración manual de títulos | No detectada en títulos Word auditados |
| Render automático | No ejecutable: falta LibreOffice/`soffice` |

Inventario fila por fila: `AUD-011_inventario_tablas.csv`. Inventario de requisitos: `AUD-011_inventario_requisitos.csv`.

## 3. Auditoría de tablas

Se auditaron las 88 tablas por orden XML, encabezado, cantidad de filas, leyenda y primera fila de datos. No hay tablas sin leyenda ni tablas con estilo distinto de `Estilo1`. Las fichas activas contienen 17 campos y no presentan celdas vacías.

Hallazgos de tablas:

- Las tablas 75–80 conservan matrices históricas de 34 requisitos; las tablas 81–85 contienen las matrices ampliadas de 61 requisitos. Ambas vistas son trazables, pero la coexistencia debe marcarse como histórica/compatibilidad para evitar que un lector use la matriz de 34 como estado vigente.
- Las tablas históricas 86–87 fueron restauradas desde DOC-02 v1.0 y etiquetadas como históricas; no forman parte del conjunto activo.
- La tabla 88 conserva la matriz de equivalencia histórica de IDs.

## 4. Auditoría de requisitos

Los 61 requisitos activos poseen código, nombre, descripción, justificación, fuente, prioridad, categoría, dependencia, riesgo, criterio de aceptación, componente, DOC-03, TEST, EVD, estado, baseline y observaciones. No se detectaron IDs activos duplicados ni nombres duplicados.

Distribución: categorías F=24, NF=12, SEC=10 y MANT=15; prioridades Alta=39, Media=20 y Baja=2. La viabilidad real de los 61 es **condicionada**, porque `v2/` no contiene implementación aprobada.

Se detectaron 29 fichas con criterio de aceptación genérico (`DOC-04 define un caso controlado...`) que aún no define condición, entrada, resultado esperado y umbral propios. Esto impide considerar la aceptación completamente verificable sin la materialización de DOC-04.

## 5. Dependencias

Se identificaron 137 relaciones declaradas. Todos los IDs referenciados existen, pero el grafo contiene ciclos entre requisitos funcionales, seguridad y calidad; por tanto, la dependencia no puede interpretarse como un orden acíclico de implementación sin depuración.

Ejemplos de ciclos detectados: `REQ-F-004 ↔ REQ-NF-002`; `REQ-F-011 ↔ REQ-SEC-002`; `REQ-F-013 ↔ REQ-SEC-004`; `REQ-F-015 ↔ REQ-SEC-005`; `REQ-MANT-009 ↔ REQ-MANT-004`. El detalle completo está en `AUD-011_matriz_dependencias.csv`.

## 6. Clasificación y solapamientos

La clasificación nominal cumple EST-001: no se detectaron requisitos activos fuera de las cuatro familias. No obstante, existen solapamientos que deben aclararse antes de congelar:

| Grupo | Riesgo |
|---|---|
| REQ-F-016…020 | API agregada y suboperaciones; definir si F-016 es requisito padre o contrato independiente. |
| REQ-NF-001, NF-004, NF-005 | Trazabilidad, coherencia y evidencia se intersectan; separar criterios de aceptación. |
| REQ-MANT-005 y MANT-011 | Histórico/respaldo y migración/restauración requieren límites explícitos. |
| REQ-MANT-001, MANT-006 y MANT-015 | Documentación, procedimientos y continuidad del conocimiento pueden solaparse. |

No se reclasificaron requisitos automáticamente.

## 7. DOC-02 ↔ DOC-03

DOC-03 v1.0 contiene 34 IDs heredados de DOC-02 v1.0. Contra DOC-02 v1.1:

- Cobertura nominal por ID: **34/61 (55,7%)**.
- Cobertura semántica por ID y nombre: **23/61 (37,7%)**.
- Los `REQ-F-001`…`REQ-F-011` compartidos no conservan el mismo significado: DOC-03 mantiene la semántica antigua y DOC-02 v1.1 renumeró el flujo.
- 27 requisitos activos nuevos no tienen diseño aprobado en DOC-03 v1.0.

La arquitectura no puede actualizarse automáticamente sin SDC y revisión de impacto; cualquier actualización debe derivarse de la baseline de requisitos que finalmente se apruebe.

Matriz completa: `AUD-011_matriz_REQ_DOC03.csv`.

## 8. REQ ↔ TEST ↔ EVD

La matriz ampliada de DOC-02 tiene correspondencia nominal **61/61** con TEST y EVD esperadas, sin códigos duplicados. Sin embargo, el repositorio contiene **0/61** casos ejecutados y **0/61** evidencias producidas: `docs/05-pruebas/` y `docs/06-evidencias/` solo tienen `.gitkeep`.

Por tanto, la cobertura planificada es 61/61 y la cobertura real es 0/61. Matriz: `AUD-011_matriz_REQ_TEST_EVD.csv`.

## 9. Trazabilidad completa

La cadena documental está nominalmente poblada en las matrices de objetivos, componentes, DOC-03, TEST, EVD, DOC-09 y defensa. La trazabilidad efectiva permanece pendiente en implementación, commits, pruebas y evidencias. Matriz: `AUD-011_matriz_trazabilidad_completa.csv`.

Se encontraron referencias de fuente no declaradas en la tabla de fuentes: `FI-011` y `FI-012`, utilizadas por 29 fichas. `FI-007` y `FI-010` fueron corregidas objetivamente a `FA-007` y `FA-010`; FI-011/FI-012 requieren decisión de origen antes de aprobar baseline.

## 10. Auditoría contra repositorio y viabilidad

| Área | Estado real |
|---|---|
| API/FastAPI | Solo carpeta `.gitkeep`; no implementada V2 |
| MySQL/Docker | Solo carpeta `.gitkeep`; no validado |
| Monitor | Solo carpeta `.gitkeep`; no validado |
| Dashboard | Solo carpeta `.gitkeep`; no validado |
| Remediación | Solo carpeta `.gitkeep`; no validado |
| Tests | Sin casos ejecutables |
| Evidencias | Sin EVD |
| Legacy | Conservado fuera de V2 como antecedente |

Los requisitos son viables únicamente como especificación condicionada. Ninguno debe declararse implementado.

## 11. Hallazgos clasificados

| Código | Severidad | Ubicación | Hallazgo | Impacto | Corrección |
|---|---|---|---|---|---|
| AUD-011-H01 | Alto | DOC-02/DOC-03, matrices y referencias | DOC-03 v1.0 conserva IDs con semántica antigua; DOC-02 v1.1 renumeró el flujo. | Trazabilidad arquitectura→requisito incorrecta para F-001…F-011 y 27 requisitos sin arquitectura. | SDC y actualización controlada de DOC-03; no corregir automáticamente. |
| AUD-011-H02 | Alto | Dependencias de 61 fichas | 137 relaciones contienen ciclos. | No existe orden determinista de diseño/prueba. | Redefinir tipo de relación y eliminar ciclos con revisión de ingeniería. |
| AUD-011-H03 | Alto | Fuente de origen de 29 fichas | `FI-011` y `FI-012` no están declaradas en FA-001…FA-010. | SSOT de fuentes no verificable. | Identificar fuente formal o sustituir por FA autorizada. |
| AUD-011-H04 | Alto | Criterios de aceptación | 29/61 usan criterio genérico sin condición medible propia. | Requisitos no plenamente verificables. | Refinar criterios en DOC-02/DOC-04 antes de baseline. |
| AUD-011-M01 | Medio | Tablas 75–85 | Coexisten matrices históricas de 34 y ampliadas de 61 sin etiqueta de vigencia suficientemente visible. | Riesgo de usar matriz obsoleta. | Marcar explícitamente “histórica v1.0” y “vigente propuesta v1.1”. |
| AUD-011-M02 | Medio | DOC-01 v0.4 | Criterio “apertura DOC-02” permanece pendiente aunque DOC-02 ya existe. | Estado documental transversal desactualizado. | Actualizar DOC-01 mediante control editorial. |
| AUD-011-M03 | Medio | Referencias DOC-03 | Varias secciones esperadas de v1.1 no existen con el mismo nombre en DOC-03 v1.0. | Referencias cruzadas ambiguas. | Alinear nombres durante SDC/DOC-03 siguiente versión. |
| AUD-011-M04 | Medio | Estado V2 | 0 componentes implementados, TEST y EVD reales. | No permite validar capacidad, pero es coherente con V2 no funcional. | Mantener estados condicionados y no sobreprometer. |
| AUD-011-M05 | Medio | Solapamientos | API padre/submódulos, evidencia/trazabilidad y mantención documental presentan fronteras difusas. | Riesgo de pruebas y aceptación duplicadas. | Definir relaciones padre-hijo y criterios diferenciados. |
| AUD-011-L01 | Bajo | Verificación visual | No fue posible renderizar por ausencia de `soffice`. | La QA visual final requiere Word/LibreOffice. | Revisar manualmente en Word antes de impresión. |
| AUD-011-L02 | Bajo | Historial de fuentes | Se corrigieron alias inequívocos, pero FI-011/FI-012 siguen pendientes. | Deuda documental acotada. | Resolver en próxima revisión. |

## 12. Correcciones aplicadas automáticamente

1. Restauración de las dos tablas históricas de REQ-F-009/010 desde DOC-02 v1.0, sin reactivar sus IDs.
2. Corrección de leyendas y secuencia de tablas a `Tabla 1`…`Tabla 88`.
3. Corrección del historial: v1.0 queda `Aprobado — Requirements Baseline`; v1.1 queda `Borrador controlado — Propuesta de ampliación`.
4. Corrección objetiva de alias `FI-007→FA-007` y `FI-010→FA-010`.
5. Corrección del estado anómalo de REQ-F-014 a estado controlado de propuesta.
6. Conservación de formato institucional y `Estilo1`.

## 13. Correcciones pendientes de decisión humana

- Aprobar o rechazar la ampliación v1.1 como nueva baseline.
- Resolver FI-011/FI-012 y confirmar fuentes formales.
- Aprobar SDC para actualizar DOC-03 y REG-002 si se congela v1.1.
- Depurar ciclos y fronteras de dependencias.
- Refinar 29 criterios de aceptación genéricos.
- Actualizar DOC-01 y matrices históricas para distinguir vigencia.

## 14. Recomendación final

DOC-02 v1.1 **no está apto para convertirse aún en Requirements Baseline**. Se recomienda **Rechazado para baseline / aprobado solo como borrador controlado**, hasta cerrar los cuatro hallazgos altos y repetir la auditoría. No debe iniciarse DOC-04 ni declararse implementación V2 aprobada con base exclusiva en esta propuesta.

### Conteo final

CRÍTICOS = 0  
ALTOS = 4  
MEDIOS = 5  
BAJOS = 2  
MEJORAS = 0

COBERTURA DE REQUERIMIENTOS = 61/61 auditados  
COBERTURA ARQUITECTÓNICA NOMINAL = 34/61  
COBERTURA ARQUITECTÓNICA SEMÁNTICA = 23/61  
COBERTURA TEST PLANIFICADA = 61/61  
COBERTURA TEST EJECUTADA = 0/61  
COBERTURA EVD GENERADA = 0/61

**ESTADO FINAL:** Rechazado para baseline; borrador controlado con observaciones bloqueantes.
