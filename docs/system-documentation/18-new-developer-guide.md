# 18. Guía de incorporación

## Primer día

1. Leer la [visión general](01-system-overview.md).
2. Seguir la [instalación](02-installation-and-execution.md) y ejecutar `uv sync` y `uv run pytest`.
3. Levantar `uv run uwr serve --port 8080` y probar Buscar, Investigar y Ayuda.
4. Leer, en este orden: `models.py`, `research/engine.py`, `core/aggregate.py`,
   `fetch/fetcher.py` y `fetch/safety.py`.

## Segundo día

Revisar [riesgos](15-risks-and-technical-debt.md) y la
[explicación del código](06-deep-code-explanation.md).

## Antes de cada cambio

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy src
uv run pytest -q
uv run mkdocs build --strict
```

## Reglas del proyecto

- Dependencias con `uv add`; confirmar `uv.lock`.
- Código en inglés, documentación en español.
- Decisiones de arquitectura como ADR en `docs/adr/`.
- Ninguna clave en el repositorio.
- Flujo de ramas y definición de terminado en `CONTRIBUTING.md`.

## Tareas frecuentes

| Quiero | Toco | Cuidado |
|---|---|---|
| Agregar un buscador | `providers/` nuevo, `factory.py`, `config.py`, `.env.example` | `expand = False` si es comunitario |
| Cambiar el orden | `ranking/ranker.py` y `docs/ranking.md` | No hay medición: el cambio es a ciegas |
| Cambiar una respuesta del chat | `web/manual.md` | Las pruebas exigen que cada título se encuentre a sí mismo |
| Agregar un formato | `extract/extractor.py` | El contenido no es confiable |
| Cambiar la respuesta de la API | `models.py`, `web/index.html`, skill `buscar-web` | Son varios consumidores |

## Cosas que sorprenden

- El motor se construye en cada solicitud.
- `.env` se lee desde la carpeta de ejecución.
- La caché vive fuera del repositorio y puede ocultar un cambio en un adaptador durante una hora.
- Las descargas rechazan direcciones locales: para probar el descargador hace falta un transporte
  simulado, no un servidor en `localhost`.
- El chat de ayuda y las preguntas frecuentes publicadas son el mismo archivo.
