# Proveedores de búsqueda

| Proveedor | Configuración | Variantes de consulta | Notas |
|---|---|---|---|
| `mwmbl` | ninguna | no | índice independiente |
| `marginalia` | `MARGINALIA_API_KEY` (`public`) | no | la clave compartida responde HTTP 429 a menudo; revisa su licencia de uso antes de un fin comercial |
| `searxng` | `SEARXNG_URL` | no | requiere el formato `json` activado |
| `brave` | `BRAVE_API_KEY` | sí | máximo 20 por consulta |
| `tavily` | `TAVILY_API_KEY` | sí | orientado a agentes |
| `serper` | `SERPER_API_KEY` | sí | entrega resultados de Google; hay que nombrarlo en `SEARCH_PROVIDERS` |
| `mock` | solo pruebas | sí | sin red |

`SEARCH_PROVIDERS=auto` usa `mwmbl`, `marginalia` y lo que esté configurado, salvo `serper`.
También acepta una lista: `SEARCH_PROVIDERS=mwmbl,searxng`.

## SearXNG propio

```bash
SEARXNG_URL=http://searxng:8080 docker compose --profile searxng up -d --build
```

`deploy/searxng/settings.yml` permite solo Mojeek, Brave, DuckDuckGo, Wikipedia, GitHub,
Stack Overflow, arXiv y Crossref. DuckDuckGo se apoya en buena parte en el índice de Bing.

Si usas la CLI fuera de Docker, define `SEARXNG_URL=http://127.0.0.1:8888`.

## Agregar uno nuevo

1. Crear el archivo en `providers/` heredando de `SearchProvider`.
2. Implementar `search`; usar `expand = False` si el servicio es comunitario.
3. Registrarlo en `providers/factory.py`.
4. Agregar pruebas y documentar límites, términos y costos.

El agregador captura los errores de cada proveedor y continúa con los demás.
