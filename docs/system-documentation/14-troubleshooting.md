# 14. Solución de problemas

## Sin resultados

| Aspecto | Detalle |
|---|---|
| Causa | Índices pequeños, consulta larga, proveedor caído o nombre mal escrito en `SEARCH_PROVIDERS` |
| Diagnóstico | Revisar `providers` y `warnings` en `uv run uwr search "x1" --json` |
| Solución | Menos palabras, probar en inglés, corregir la variable, activar SearXNG |
| Archivos | `providers/factory.py` |
| Riesgo | Ninguno |

## Aviso HTTP 429

| Aspecto | Detalle |
|---|---|
| Causa | Límite del proveedor, habitual con la clave `public` de Marginalia |
| Diagnóstico | `Provider marginalia failed: HTTP 429` |
| Solución | Esperar o definir `MARGINALIA_API_KEY` |
| Archivos | `providers/marginalia.py` |
| Riesgo | Una clave propia queda en `.env`: no confirmarla |

## Aviso de PermissionError al investigar

| Aspecto | Detalle |
|---|---|
| Causa | `robots.txt` no permite la descarga |
| Diagnóstico | Abrir `/robots.txt` del sitio |
| Solución | Leer la página en el navegador |
| Archivos | `fetch/robots.py` |
| Riesgo | `RESPECT_ROBOTS=false` lo evita para todos los sitios y puede incumplir sus reglas |

## Aviso de UnsafeUrlError

| Aspecto | Detalle |
|---|---|
| Causa | Destino privado o nombre que no resuelve |
| Diagnóstico | Resolver el nombre; algunas VPN y filtros DNS devuelven direcciones privadas (`INFERENCIA`) |
| Solución | Revisar la red; es la protección esperada |
| Archivos | `fetch/safety.py` |
| Riesgo | Relajar la validación abre acceso a la red interna |

## Aviso de ValueError

| Aspecto | Detalle |
|---|---|
| Causa | Documento mayor que el límite o demasiadas redirecciones |
| Diagnóstico | El aviso incluye la URL |
| Solución | Subir `MAX_DOCUMENT_BYTES` si es por tamaño |
| Archivos | `fetch/fetcher.py` |
| Riesgo | Más memoria y tiempo por documento |

## La profundidad deep no investiga más que quick

| Aspecto | Detalle |
|---|---|
| Causa | Sin proveedores comerciales solo va la pregunta original; con ellos, máximo dos rondas |
| Diagnóstico | Campos `iterations` y `queries_executed` |
| Solución | Ninguna por configuración |
| Archivos | `research/engine.py`, `research/planner.py` |
| Riesgo | Cambiarlo en el código aumenta el consumo de cuota |

## Acentos ilegibles o texto basura en una fuente

| Aspecto | Detalle |
|---|---|
| Causa | La página no usa UTF-8, o el contenido es binario |
| Diagnóstico | Revisar la cabecera `Content-Type` del sitio |
| Solución | Abrir el original |
| Archivos | `extract/extractor.py` |
| Riesgo | Ninguno |

## SearXNG no aparece

| Aspecto | Detalle |
|---|---|
| Causa | `SEARXNG_URL` vacío al encender, o formato `json` desactivado |
| Diagnóstico | Lista `providers` de una búsqueda |
| Solución | Dentro de Compose `http://searxng:8080`; con la terminal local `http://127.0.0.1:8888` |
| Archivos | `docker-compose.yml`, `deploy/searxng/settings.yml` |
| Riesgo | Recrear contenedores borra su caché |

## Resultados repetidos tras cambiar la configuración

| Aspecto | Detalle |
|---|---|
| Causa | Caché vigente; la clave no incluye la dirección del proveedor |
| Diagnóstico | Repetir con otra consulta |
| Solución | Esperar una hora o borrar el archivo |
| Archivos | `core/aggregate.py`, `storage/cache.py` |
| Riesgo | Se pierde la caché; no hay otro dato en ella |

## Puerto 8000 ocupado

| Aspecto | Detalle |
|---|---|
| Causa | Contenedores encendidos u otro programa |
| Diagnóstico | `docker ps` |
| Solución | `uv run uwr serve --port 8080` |
| Archivos | `cli.py` |
| Riesgo | Ninguno |
