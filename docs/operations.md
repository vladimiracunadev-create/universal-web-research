# Operaciones

## Docker

```bash
docker compose up --build
```

Los puertos se publican solo en `127.0.0.1`. Para SearXNG, ver [Proveedores](providers.md).

## Health check

```bash
curl http://localhost:8000/health
```

## Variables relevantes

| Variable | Default | Descripción |
|---|---:|---|
| `REQUEST_TIMEOUT_SECONDS` | 12 | timeout por request |
| `MAX_DOCUMENT_BYTES` | 5000000 | límite por documento |
| `CACHE_PATH` | `~/.cache/universal-web-research/cache.sqlite3` | cache SQLite |
| `CACHE_TTL_SECONDS` | 3600 | vigencia de la caché de búsquedas |
| `SEARCH_PROVIDERS` | `auto` | proveedores activos |
| `RESPECT_ROBOTS` | `true` | respeta reglas robots.txt |
| `LOG_LEVEL` | `INFO` | reservada: hoy no tiene efecto |

## Producción

Recomendaciones:

- reverse proxy;
- TLS;
- rate limiting;
- métricas;
- almacenamiento persistente para cache;
- secretos en secret manager;
- workers según CPU y volumen;
- egress policy.
