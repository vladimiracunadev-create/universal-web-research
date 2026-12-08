# 10. Configuración

`config.py` lee variables de entorno y un archivo `.env` de la carpeta de trabajo. Las variables
desconocidas se ignoran (`extra="ignore"`). La plantilla es `.env.example`.

| Variable | Valor por defecto | Efecto |
|---|---|---|
| `SEARCH_PROVIDERS` | `auto` | `auto` o lista separada por comas |
| `MWMBL_URL` | `https://mwmbl.org` | Dirección de Mwmbl. `NO DOCUMENTADO EN EL REPOSITORIO` |
| `MARGINALIA_URL` | `https://api2.marginalia-search.com` | Dirección de Marginalia. `NO DOCUMENTADO EN EL REPOSITORIO` |
| `MARGINALIA_API_KEY` | `public` | Clave de Marginalia |
| `SEARXNG_URL` | vacío | Activa SearXNG |
| `BRAVE_API_KEY` | vacío | Activa Brave |
| `TAVILY_API_KEY` | vacío | Activa Tavily |
| `SERPER_API_KEY` | vacío | Deja disponible Serper; hay que nombrarlo |
| `USER_AGENT` | `UniversalWebResearch/0.2 (+URL del repositorio)` | Identificación en Mwmbl, Marginalia, páginas y `robots.txt` |
| `REQUEST_TIMEOUT_SECONDS` | `12` | Espera por operación de red |
| `MAX_DOCUMENT_BYTES` | `5000000` | Tamaño máximo por página |
| `RESPECT_ROBOTS` | `true` | Aplica `robots.txt` |
| `CACHE_PATH` | `~/.cache/universal-web-research/cache.sqlite3` | Archivo de caché |
| `CACHE_TTL_SECONDS` | `3600` | Vigencia |
| `APP_ENV` | `development` | **Sin efecto**: no se lee en el código |
| `LOG_LEVEL` | `INFO` | **Sin efecto**: no se lee en el código |

Solo en Compose: `SEARXNG_SECRET`, con un valor por defecto pensado para uso local. Compose fija
`CACHE_PATH` y toma `SEARXNG_URL` del entorno o del `.env`.

## Selección de proveedores

| Situación | Resultado |
|---|---|
| `auto` sin claves | `mwmbl`, `marginalia` |
| `auto` con `SEARXNG_URL` | Se agrega `searxng` |
| `auto` con clave de Serper | Serper **no** se agrega |
| Nombre mal escrito o sin su clave | Se ignora sin aviso |
| Ningún nombre válido | Aviso `No search providers are configured.` |

## Valores fijos en el código

| Valor | Ubicación |
|---|---|
| 6 descargas simultáneas | `research/engine.py`, `FETCH_CONCURRENCY` |
| 5 redirecciones | `fetch/fetcher.py` |
| 512.000 bytes de `robots.txt` | `fetch/robots.py` |
| Umbral de cobertura 0,85 | `research/engine.py` |
| Pesos del ranking | `ranking/ranker.py` |
