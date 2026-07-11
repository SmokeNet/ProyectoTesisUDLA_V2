# Operación V2 — Vertical Slice 1

Estado: implementación parcial. No constituye baseline funcional hasta validar Docker y MySQL reales.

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
```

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

- Docker Desktop está detenido en este entorno.
- EVD-013 acredita validación estática de Compose, no ejecución de contenedores.
- EVD-042 y EVD-050 acreditan pruebas unitarias/locales.
- MySQL, persistencia Docker y reconstrucción limpia siguen pendientes de ejecución.
