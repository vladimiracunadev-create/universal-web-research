# 05. Referencia técnica

## Motor

| Firma | Propósito y retorno | Errores y efectos | Lo llama | Riesgo al modificar |
|---|---|---|---|---|
| `build_engine() -> ResearchEngine` | Arma el motor desde `settings` | Crea la carpeta y la tabla de caché | API, CLI, ejemplo | Alto: define qué se usa en producción |
| `ResearchEngine.search(request)` | `SearchResponse` ordenada sin descargar | Red hacia proveedores | `/v1/search`, `uwr search` | Medio |
| `ResearchEngine.research(request)` | `ResearchResponse` por rondas | Red y descargas; los fallos van a `warnings` | `/v1/research`, `uwr research` | Alto |
| `ResearchEngine._fetch_extract(result, limiter)` | Descarga bajo semáforo y extrae | Propaga excepciones, que `research` captura | `research` | Medio |
| `_from_snippet(result)` | Documento con `evidence="snippet"` | | Motor | Alto: sostiene la etiqueta de evidencia |
| `_view(doc)` | `SourceView` con resumen de 240 caracteres | | Motor | Bajo; cambia el contrato de salida |

## Búsqueda

| Firma | Propósito y retorno | Errores y efectos | Lo llama | Riesgo al modificar |
|---|---|---|---|---|
| `SearchAggregator.search(query, *, expanded=False)` | Par (resultados, avisos) | Captura las excepciones de cada proveedor | Motor | Alto: sin la captura, un fallo tumba todo |
| `SearchAggregator._cached(provider, query)` | Lee o llena la caché | Escribe en SQLite solo si hay resultados | `search` | Medio: la clave define qué se reutiliza |
| `normalize_url(value) -> str` | Esquema y dominio en minúsculas, sin fragmento ni rastreadores | | Agregador, motor | Medio: afecta la deduplicación |
| `build_providers(settings)` | Proveedores pedidos o automáticos | Un nombre desconocido o sin clave se ignora sin aviso | `build_engine` | Alto: la exclusión de Serper vive aquí |
| `SearchProvider.search(query)` | Contrato abstracto, lista de `SearchResult` | Errores de httpx o de validación | Agregador | Alto |
| `QueryPlanner.plan(query, depth, iteration=0)` | 1, 3, 5 o 7 variantes | | Motor | Alto: controla el costo con proveedores comerciales |

## Descarga y extracción

| Firma | Propósito y retorno | Errores y efectos | Lo llama | Riesgo al modificar |
|---|---|---|---|---|
| `SafeFetcher.fetch(url)` | `FetchedDocument`, hasta 5 redirecciones | `UnsafeUrlError`, `PermissionError`, `ValueError`, errores httpx | Motor | Crítico: frontera de seguridad |
| `validate_public_http_url(url) -> None` | Rechaza esquemas y direcciones no públicas | `UnsafeUrlError`; resuelve DNS | Descargador, robots | Crítico |
| `RobotsPolicy.allowed(client, url, user_agent)` | Booleano; recuerda por origen | Permite si no obtiene un `200` válido | Descargador | Medio |
| `UniversalExtractor.extract(fetched, source)` | `ExtractedDocument` según tipo de contenido | Errores de pypdf se propagan | Motor | Medio |

## Orden, cobertura y síntesis

| Firma | Propósito y retorno | Errores y efectos | Lo llama | Riesgo al modificar |
|---|---|---|---|---|
| `Ranker.rank(query, docs)` | Asigna `score` y ordena | Modifica los objetos recibidos | Motor | Medio |
| `EvidenceVerifier.coverage(docs) -> float` | 0 a 1 según dominios y volumen | | Motor | Medio: decide si hay otra ronda |
| `ExtractiveSynthesizer.synthesize(query, docs)` | Texto con cinco extractos de 500 caracteres | | Motor | Bajo |

## Caché y ayuda

| Firma | Propósito y retorno | Errores y efectos | Lo llama | Riesgo al modificar |
|---|---|---|---|---|
| `SQLiteCache(path)` | Crea carpeta y tabla | Falla si la ruta no es escribible | `build_engine` | Medio |
| `SQLiteCache.get(key, max_age_seconds=None)` | `dict` o `None` | Abre y cierra la conexión | Agregador | Medio |
| `SQLiteCache.set(key, value) -> None` | Inserta o reemplaza | Escribe en disco | Agregador | Medio |
| `help.sections()` | Secciones del manual | Lee el archivo una vez (`lru_cache`) | `answer`, pruebas | Bajo |
| `help.answer(question) -> HelpResponse` | Sección con más palabras en común | | `/v1/help` | Bajo; cubierto por pruebas |

## Modelos y límites

| Modelo | Campos | Límites |
|---|---|---|
| `SearchRequest` | `query`, `max_results=10` | 2 a 500 caracteres; 1 a 50 |
| `ResearchRequest` | `query`, `depth=normal`, `max_results=12` | 2 a 2.000 caracteres; 1 a 50 |
| `HelpRequest` | `question` | 1 a 300 caracteres |
| `SearchResult` | `title`, `url`, `snippet`, `provider`, `published_at` | `url` debe ser HTTP(S) |
| `FetchedDocument` | `url`, `content_type`, `body`, `status_code` | |
| `ExtractedDocument` | `title`, `url`, `text`, `provider`, `published_at`, `score`, `evidence` | `evidence`: `page` o `snippet` |
