# 19. Matriz de trazabilidad

| Funcionalidad | Interfaz | Módulo y función | Datos | Prueba |
|---|---|---|---|---|
| Buscar | Botón, `uwr search`, `/v1/search` | `engine.search`, `aggregator.search`, `ranker.rank` | Tabla `cache` | `test_aggregate`, `test_providers`; la ruta no tiene prueba |
| Investigar | Botón, `uwr research`, `/v1/research` | `engine.research` | `cache`; páginas en memoria | `test_engine` (solo fallo de descarga) |
| Fusión sin duplicados | Interna | `aggregate.search`, `normalize_url` | | `test_aggregate`, `test_urltools` |
| Selección de proveedores | `SEARCH_PROVIDERS` | `factory.build_providers` | | `test_auto_providers_are_keyless_and_exclude_google` |
| Variantes solo a comerciales | `--depth` | `planner.plan`, atributo `expand` | | `test_planner`, `test_cache_avoids_second_call_and_variants_skip_community` |
| Caché de una hora | Automática | `aggregate._cached`, `SQLiteCache` | `cache` | La misma prueba; el vencimiento no se prueba |
| Bloqueo de destinos privados | Al investigar | `safety.validate_public_http_url` | | `test_safety` |
| Respeto de `robots.txt` | Al investigar | `RobotsPolicy.allowed` | Memoria | Sin prueba |
| Límite de tamaño y redirecciones | Al investigar | `SafeFetcher.fetch` | | Sin prueba |
| Extracción HTML y PDF | Al investigar | `UniversalExtractor.extract` | | Sin prueba |
| Etiqueta de evidencia | Respuesta y web | `_from_snippet`, `_view` | | `test_engine` |
| Orden por puntaje | Respuesta | `Ranker.rank` | | `test_ranker` |
| Resumen extractivo | Campo `answer` | `ExtractiveSynthesizer` | | Sin aserciones sobre el texto |
| Chat de ayuda | Botón, `/v1/help` | `help.answer` | `web/manual.md` | `test_help` |
| Salud | `/health` | `app.health` | | Sin prueba |

Los módulos de prueba están en `tests/`.
