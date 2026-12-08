# 13. Despliegue y operación

## Opciones

| Entorno | Cómo | Para |
|---|---|---|
| Local | `uv run uwr serve` | Un usuario |
| Compose | `docker compose up -d --build` | Un usuario o servidor propio |
| Servidor propio | Compose más túnel SSH | Varios equipos del mismo dueño |

No exponer el puerto a una red: no hay autenticación. Los pasos detallados y costos de referencia
están en [puesta en marcha](../despliegue.md).

## Imagen

Parte de `python:3.12-slim`, copia uv desde `ghcr.io/astral-sh/uv:0.13`, instala con
`uv sync --locked --no-dev --no-editable`, crea el usuario `app` y ejecuta uvicorn en el puerto
8000. No define `HEALTHCHECK`. SearXNG usa la etiqueta `latest`, así que dos despliegues pueden
traer versiones distintas.

## Operación diaria

| Tarea | Orden |
|---|---|
| Estado | `curl http://127.0.0.1:8000/health` |
| Registros | `docker compose logs -f` |
| Actualizar | `git pull` y `docker compose --profile searxng up -d --build` |
| Apagar | `docker compose --profile searxng down` |
| Vaciar caché local | Borrar `~/.cache/universal-web-research/` |

No hay métricas, trazas ni registros propios. `/health` responde bien aunque todos los proveedores
estén caídos. Para saberlo hay que mirar los `warnings` de una búsqueda.

Respaldo: los únicos datos propios del usuario son `.env`; la caché se regenera.

## Publicación del sitio y versiones

`pages.yml` publica la portada `landing/` en la raíz y MkDocs en `/docs/`. Como esta carpeta está
dentro de `docs/`, `INFERENCIA`: **también se publica** con el sitio.

La versión aparece en `pyproject.toml`, en `__init__.py` y, abreviada, en `config.user_agent` y
`.env.example`. El procedimiento está en [publicar una versión](../release.md).

## Regenerar los PDF

El generador es `docs/system-documentation/assets/build_pdf.py`. Lee versión y commit del
repositorio. Necesita Chrome o Edge y, para los diagramas, `mmdc`
(`@mermaid-js/mermaid-cli`).

```bash
uv run --no-project --with markdown python docs/system-documentation/assets/build_pdf.py
```

Para un solo documento se agrega `--only 03-architecture.md`. Sin `mmdc`, los diagramas quedan como
código con un aviso y el programa informa cuántos.
