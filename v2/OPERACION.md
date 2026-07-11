# Operación V2 — Vertical Slices 1 a 3

Estado: núcleo, observación, incidentes y remediación controlada validados en Docker. La cobertura total de requisitos continúa en desarrollo.

## Prerrequisitos

- Docker Desktop con motor Linux iniciado.
- Puertos locales 8000 y 8080 disponibles.
- `v2/docker/.env` creado desde `.env.example`, con valores de laboratorio no versionados.

## Validación y despliegue

```powershell
docker version
docker compose version
docker compose --env-file v2/docker/.env -f v2/docker/docker-compose.yml config --quiet
docker compose --env-file v2/docker/.env -f v2/docker/docker-compose.yml up --build -d
docker compose --env-file v2/docker/.env -f v2/docker/docker-compose.yml ps
```

## Comprobaciones

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health/live
Invoke-RestMethod http://127.0.0.1:8000/health/ready
Invoke-RestMethod http://127.0.0.1:8000/api/v1/status
Invoke-WebRequest http://127.0.0.1:8080/health.html
Invoke-WebRequest http://127.0.0.1:8081/
```

## Escenario seguro de demostración: degradación y restauración

El control del sitio vigilado es exclusivo del laboratorio. Use el token de `LAB_CONTROL_TOKEN`; no lo registre en evidencias, consola compartida ni Git. La API solo admite `restore_controlled_site`: una acción distinta se escala sin ejecutarse.

```powershell
$control = (Get-Content v2/docker/.env | Where-Object { $_ -match '^LAB_CONTROL_TOKEN=' }).Split('=',2)[1]
$api = (Get-Content v2/docker/.env | Where-Object { $_ -match '^API_WRITE_KEY=' }).Split('=',2)[1]
Invoke-RestMethod -Method Post http://127.0.0.1:8080/control/degrade -Headers @{ 'X-Lab-Control-Key'=$control }
$observation = Invoke-RestMethod -Method Post http://127.0.0.1:8000/api/v1/services/<codigo>/observations/run -Headers @{ 'X-API-Key'=$api }
Invoke-RestMethod -Method Post "http://127.0.0.1:8000/api/v1/incidents/$($observation.incident_id)/remediate" -Headers @{ 'X-API-Key'=$api } -ContentType 'application/json' -Body '{"action":"restore_controlled_site"}'
```

La última llamada restaura el sitio, crea una observación de revalidación y resuelve el incidente solo si el resultado es saludable. Si falla, o se pide una acción fuera de lista blanca, el incidente queda `escalated` y se genera evento auditable.

MySQL no publica puerto al host. La verificación SQL se ejecuta dentro del contenedor:

```powershell
docker compose --env-file v2/docker/.env -f v2/docker/docker-compose.yml exec mysql sh -lc 'mysql -u"$MYSQL_USER" -p"$MYSQL_PASSWORD" "$MYSQL_DATABASE" -e "SELECT version, applied_at FROM schema_metadata;"'
```

## Detención y reversión segura

```powershell
docker compose --env-file v2/docker/.env -f v2/docker/docker-compose.yml down
```

No utilizar `down -v` durante operación normal. El volumen solo puede eliminarse mediante un procedimiento explícitamente autorizado y respaldado.

## Limitaciones actuales

- El control de degradación/restauración es un simulador local, no actúa sobre infraestructura real.
- No se implementan bloqueos permanentes, borrado de datos ni ejecución de comandos del anfitrión.
- EVD-007, EVD-008, EVD-048 y EVD-049 acreditan escenarios de laboratorio; no acreditan un WAF, SIEM, SOC ni cobertura de producción.
- Dashboard, Security Watcher, métricas ampliadas y los demás requisitos siguen sujetos a sus vertical slices trazados.
