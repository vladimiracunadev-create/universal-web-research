# 04. Mapa del código

36 archivos `.py` en `src/universal_web_research/` con 1.239 líneas (9 son `__init__.py` vacíos),
8 archivos de prueba, una página web y un manual.

## Paquete

| Ubicación | Líneas | Responsabilidad | Depende de | Lo usa | Estado |
|---|---:|---|---|---|---|
| `__init__.py` | 1 | `__version__` | | `api/app.py` | Activo |
| `config.py` | 33 | `Settings` y `settings` | pydantic-settings | `api/app.py`, `providers/factory.py` | Activo |
| `models.py` | 79 | Modelos y límites de entrada | pydantic | Casi todo | Activo |
| `cli.py` | 63 | Comandos `search`, `research`, `serve` | `build_engine`, typer, uvicorn | Punto de entrada `uwr` | Activo |
| `api/app.py` | 71 | Rutas HTTP y `build_engine` | Todo el motor | `cli.py`, `examples/basic.py` | Activo |
| `help.py` | 98 | Chat de ayuda por palabras clave | `web/manual.md` | `api/app.py` | Activo |
| `core/aggregate.py` | 65 | Consultar, cachear y fusionar | proveedores, caché | Motor | Activo |
| `core/urltools.py` | 16 | Normalizar URL | | Agregador, motor | Activo |
| `providers/base.py` | 14 | Contrato `SearchProvider` | | Proveedores | Activo |
| `providers/factory.py` | 39 | Elegir proveedores | `Settings` | `build_engine` | Activo |
| `providers/mwmbl.py` | 44 | Adaptador Mwmbl | httpx | Fábrica | Activo |
| `providers/marginalia.py` | 38 | Adaptador Marginalia | httpx | Fábrica | Activo |
| `providers/searxng.py` | 34 | Adaptador SearXNG | httpx | Fábrica | Activo |
| `providers/brave.py` | 36 | Adaptador Brave | httpx | Fábrica | Activo, sin pruebas propias |
| `providers/tavily.py` | 35 | Adaptador Tavily | httpx | Fábrica | Activo, sin pruebas propias |
| `providers/serper.py` | 32 | Adaptador Serper | httpx | Fábrica | Activo, solo bajo pedido |
| `providers/mock.py` | 12 | Proveedor simulado | | Pruebas | Solo pruebas |
| `fetch/fetcher.py` | 71 | Descarga con límites | `safety`, `robots` | Motor | Activo |
| `fetch/robots.py` | 32 | Reglas `robots.txt` | `safety` | Descargador | Activo |
| `fetch/safety.py` | 30 | Validar destino público | `ipaddress`, `socket` | Descargador, robots | Activo |
| `extract/extractor.py` | 36 | Texto desde HTML, PDF o texto | trafilatura, pypdf | Motor | Activo |
| `ranking/ranker.py` | 73 | Puntaje heurístico | | Motor | Activo |
| `research/engine.py` | 156 | Orquestador | Resto del motor | API, CLI | Activo |
| `research/planner.py` | 36 | Variantes de consulta | | Motor | Activo |
| `research/synthesizer.py` | 31 | Resumen extractivo | | Motor | Activo |
| `verification/verifier.py` | 15 | Medida de cobertura | | Motor | Activo |
| `storage/cache.py` | 49 | Caché SQLite | `sqlite3` | Agregador | Activo |
| `web/index.html` | 153 | Interfaz web sin dependencias | La API | `GET /` | Activo |
| `web/manual.md` | 120 | Manual y 14 respuestas del chat | | `help.py`, MkDocs | Activo |

## Fuera del paquete

| Ubicación | Responsabilidad |
|---|---|
| `tests/` | 36 casos (ver [pruebas](12-testing-and-quality.md)) |
| `examples/basic.py` | Uso del motor desde Python |
| `Dockerfile`, `docker-compose.yml`, `deploy/searxng/settings.yml` | Contenedores |
| `.github/` | CI, CodeQL, Pages, Dependabot y plantillas |
| `.claude/skills/buscar-web`, `.claude/agents/investigador-web.md` | Uso desde Claude Code |
| `docs/`, `mkdocs.yml`, `landing/` | Sitio publicado |
| `pyproject.toml`, `uv.lock` | Dependencias: 9 directas de ejecución y 6 de desarrollo |

`MANIFEST.json` y `.data/` existen en la copia local analizada pero están ignorados por git; el
manifiesto declara la versión 0.1.0. Son restos, no parte del sistema.
