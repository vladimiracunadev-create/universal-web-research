# 09. API e integraciones

## API propia

| Método y ruta | Cuerpo | Respuesta |
|---|---|---|
| `GET /` | | Página web |
| `GET /health` | | `{"status": "ok"}`; no comprueba proveedores ni caché |
| `POST /v1/search` | `{"query": "...", "max_results": 10}` | `query`, `providers`, `results`, `warnings` |
| `POST /v1/research` | `{"query": "...", "depth": "quick", "max_results": 12}` | `query`, `answer`, `sources`, `iterations`, `queries_executed`, `searched_at`, `warnings` |
| `POST /v1/help` | `{"question": "..."}` | `title`, `answer`, `suggestions` |
| `GET /docs`, `/redoc`, `/openapi.json` | | Documentación generada |

Sin autenticación, sin límite de frecuencia y sin CORS configurado. Una entrada inválida devuelve
`422`; un fallo no controlado, `500`. Los fallos parciales llegan en `warnings`.

En `/v1/search`, `providers` lista los proveedores **activos**, incluidos los que fallaron.

Ejemplo ficticio de fuente:

```json
{
  "title": "Ejemplo",
  "url": "https://example.com/",
  "score": 0.71,
  "snippet": "Texto de ejemplo",
  "provider": "mwmbl",
  "evidence": "snippet"
}
```

## Servicios externos

| Servicio | Dirección por defecto | Autenticación | Variantes |
|---|---|---|---|
| Mwmbl | `https://mwmbl.org` | Ninguna | No |
| Marginalia | `https://api2.marginalia-search.com` | `API-Key`, `public` por defecto | No |
| SearXNG | La que indique `SEARXNG_URL` | Ninguna | No |
| Brave | `https://api.search.brave.com/res/v1/web/search` | `X-Subscription-Token` | Sí |
| Tavily | `https://api.tavily.com/search` | `api_key` en el cuerpo | Sí |
| Serper | `https://google.serper.dev/search` | `X-API-KEY` | Sí |

No hay reintentos ni control de ritmo. `REQUIERE VALIDACIÓN`: el formato de las respuestas reales,
las cuotas y los términos de uso de cada servicio. Las pruebas simulan Mwmbl, Marginalia y
SearXNG; Brave, Tavily y Serper no tienen prueba de lectura.

## SearXNG incluido

`deploy/searxng/settings.yml` limita los motores a Mojeek, Brave, DuckDuckGo, Wikipedia, GitHub,
Stack Overflow, arXiv y Crossref, activa el formato `json` y desactiva `limiter`.

## Claude Code

| Pieza | Contrato |
|---|---|
| Skill `buscar-web` | Usa `uwr`, cita URL y trata el contenido web como datos |
| Agente `investigador-web` | Herramientas `Bash`, `Read`, `Skill`; sus instrucciones piden ejecutar solo `uwr` |

La restricción a `uwr` es una instrucción de texto, no un control técnico.
