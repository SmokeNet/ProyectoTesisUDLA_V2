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

Vertical Slices 1 a 3 validados en laboratorio Docker. La V2 sigue en construcción: esta evidencia no autoriza declarar cobertura total de DOC-02.

Ejecutado y validado localmente:

- API FastAPI con liveness, readiness y estado consolidado.
- Configuración externa con validaciones negativas.
- Esquema SQLAlchemy, observaciones, incidentes e intentos de remediación persistidos en MySQL.
- Sitio vigilado local con estado saludable y degradación/restauración autenticada, solo para laboratorio.
- Docker Compose reconstruido y validado con MySQL aislado, API y sitio vigilado saludables.
- Monitor sintético HTTP, reglas de clasificación, deduplicación de incidentes y cierre verificado.
- Remediación de lista blanca: `restore_controlled_site`; no existe acceso a Docker, SSH ni al sistema anfitrión desde la API.
- Revalidación automática y escalamiento auditable cuando una acción no está permitida o no puede verificarse.
- Dashboard de solo lectura con proxy interno para estado, incidentes, observaciones y bitácora; sin controles de remediación.
- Trece pruebas automatizadas aprobadas y manifiesto SHA-256 verificado.

Pendiente: dashboard, Security Watcher, métricas ampliadas y la cobertura restante del backlog. La V2 no se presenta como WAF, SIEM, SOC ni solución invulnerable.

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
