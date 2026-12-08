# 12. Pruebas y calidad

## Resultados obtenidos

Ejecutados el 8 de diciembre de 2026 en Windows 11 con un entorno temporal creado desde `uv.lock`.
Los archivos de `src/` y `tests/` no cambiaron entre esa ejecución y el commit analizado.

| Comprobación | Resultado |
|---|---|
| `uv run pytest -q` | 36 aprobadas, 1 advertencia de `urllib3` por soporte SOCKS ausente |
| `uv run ruff check .` | Sin hallazgos |
| `uv run ruff format --check .` | Conforme |
| `uv run mypy src` | Sin errores en 36 archivos |
| `uv run mkdocs build --strict` | Construye |
| Cobertura con `pytest-cov` (no es parte del proyecto) | 72 % de 669 sentencias |

## Casos

| Archivo | Casos | Qué comprueba |
|---|---:|---|
| `test_help.py` | 20 | 14 títulos del manual, 5 frases cotidianas, 1 pregunta ajena |
| `test_safety.py` | 5 | Direcciones y esquemas bloqueados |
| `test_providers.py` | 5 | Lectura de tres proveedores, selección sin Google, caché y variantes |
| `test_planner.py` | 2 | Tamaño de `quick` y `deep` |
| `test_aggregate.py` | 1 | Deduplicación |
| `test_engine.py` | 1 | Descarga fallida conservada como `snippet` |
| `test_ranker.py` | 1 | El documento relevante queda primero |
| `test_urltools.py` | 1 | Quita rastreadores y fragmento |

## Cobertura por zona

| Módulo | Cobertura | Sin probar |
|---|---:|---|
| `api/app.py`, `cli.py` | 0 % | Rutas y comandos |
| `fetch/robots.py` | 32 % | La lógica de reglas |
| `fetch/fetcher.py` | 37 % | Redirecciones, límite de bytes, revalidación |
| `providers/brave.py`, `serper.py`, `tavily.py` | 37 a 47 % | Lectura de respuestas |
| `extract/extractor.py` | 48 % | HTML y PDF |
| `help.py`, `storage/cache.py`, `core/urltools.py` | 100 % | |

La parte con más peso de seguridad, el descargador, es de las menos probadas.

Tampoco hay pruebas de la interfaz web, contra servicios reales, de calidad de resultados ni de
carga.

## Puertas de la integración continua

`ci.yml` corre en Python 3.12 y 3.13: ruff (revisión y formato), mypy, pytest y documentación
estricta; otro trabajo construye la imagen. `codeql.yml` analiza en cada cambio y cada lunes. No
hay umbral de cobertura ni revisión de Markdown en CI, aunque existe `.markdownlint-cli2.jsonc`.
