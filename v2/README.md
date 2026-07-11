# V2 — Ecosistema de observabilidad y auto-remediación

## Fuente normativa

- DOC-02 v1.2 — Requirements Baseline.
- DOC-03 v1.1 — Architecture Baseline.
- BL-002 v0.1 — baseline documental para implementación.

## Objetivo

Implementar un prototipo modular de observación sintética, registro persistente, respuesta automatizada segura, revalidación y evidencia verificable. La solución no reemplaza un WAF, SIEM, SOC ni plataforma empresarial de continuidad.

## Flujo operacional

`Observación → Detección → Registro → Remediación → Revalidación → Evidencia`

## Estado real

Vertical Slice 1 en desarrollo.

Ejecutado y validado localmente:

- API FastAPI con liveness, readiness y estado consolidado.
- Configuración externa con validaciones negativas.
- Esquema SQLAlchemy y persistencia local tras reinicio del motor.
- Sitio vigilado local con HTTP 200 y contenido esperado.
- Docker Compose validado estáticamente para MySQL, API y sitio vigilado.
- Cinco pruebas automatizadas aprobadas.
- EVD-013, EVD-042 y EVD-050 con manifiesto SHA-256 válido.

Pendiente: Docker Desktop está detenido. No se ha ejecutado build, MySQL real, persistencia de volumen ni reconstrucción limpia. La V2 aún no constituye baseline funcional.

## Estructura

- `api/`: contratos FastAPI y persistencia.
- `database/`: inicialización controlada del esquema.
- `docker/`: despliegue reproducible.
- `sitio-vigilado/`: objetivo HTTP local controlado.
- `observability/`: configuración, reglas, logging y evidencias.
- `tests/`: pruebas automatizadas.
- `scripts/`: automatización y trazabilidad.
- `BACKLOG_V2.csv`: estado real de los 61 requisitos.

## Pruebas locales

```powershell
$env:PYTHONPATH='v2'
v2\.venv\Scripts\python.exe -m pytest v2\tests -q
docker compose --env-file v2/docker/.env.example -f v2/docker/docker-compose.yml config --quiet
```

## Despliegue

Consulte [OPERACION.md](OPERACION.md). Copie `.env.example` como `.env`, sustituya todos los valores `change_this_*` por secretos locales y nunca versione ese archivo.
