# Pruebas

```bash
uv sync
uv run pytest
```

| Archivo | Cubre |
|---|---|
| `test_aggregate.py` | Deduplicación de URL |
| `test_providers.py` | Lectura de respuestas, selección sin Google, caché |
| `test_engine.py` | Descarga fallida que conserva el resumen etiquetado |
| `test_help.py` | Que cada pregunta del manual encuentre su respuesta |
| `test_safety.py` | Bloqueo de direcciones no públicas |
| `test_planner.py`, `test_ranker.py`, `test_urltools.py` | Variantes, orden y normalización |

## Lo que no está cubierto

- El descargador y `robots.txt` están poco cubiertos; la API y la terminal no tienen pruebas.
- No hay pruebas contra los buscadores reales: las respuestas se simulan.
- No hay pruebas automáticas de la interfaz web; se revisa a mano en el navegador.
- No hay medición de calidad de resultados ni pruebas de carga.
- La extracción de PDF no tiene prueba propia.
