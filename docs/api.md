# API

La documentación interactiva queda en `http://127.0.0.1:8000/docs`. La API no tiene autenticación:
úsala solo en local.

## `GET /`

Interfaz web.

## `POST /v1/help`

Chat de ayuda: `{ "question": "..." }` devuelve `title`, `answer` y `suggestions` desde el
[manual](manual.md). No usa la red.

## `GET /health`

Comprueba que el proceso está vivo.

## `POST /v1/search`

Resultados ordenados, sin descargar páginas.

```json
{ "query": "podman alternative to docker", "max_results": 10 }
```

Devuelve `query`, `providers`, `results` y `warnings`.

## `POST /v1/research`

Descarga y lee las páginas.

```json
{ "query": "static site generators", "depth": "quick", "max_results": 12 }
```

- `depth`: `quick | normal | deep | exhaustive`. Las variantes de consulta solo van a proveedores
  comerciales; con índices comunitarios se hace una sola ronda.
- Devuelve `answer`, `sources`, `iterations`, `queries_executed`, `searched_at` y `warnings`.

Cada fuente incluye `provider` y `evidence` (`page` o `snippet`).

## Errores

- `422`: entrada inválida.
- `500`: fallo inesperado.
- Los fallos parciales llegan en `warnings`.
