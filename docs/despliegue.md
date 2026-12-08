# Puesta en marcha, costos y almacenamiento

Qué hay que levantar, dónde, cuánto cuesta y qué información se guarda.

## Arquitectura

```mermaid
flowchart LR
    N[Navegador, terminal o Claude] --> API
    subgraph tu[Tu equipo o servidor]
        API[API y web<br/>puerto 8000] --> C[(Caché SQLite<br/>1 hora)]
        API --> SX[SearXNG opcional<br/>puerto 8888]
    end
    API --> MW[Mwmbl]
    API --> MA[Marginalia]
    API --> P[Páginas web]
    SX --> M[Mojeek, Brave, DuckDuckGo y otros]
```

| Pieza | Obligatoria | Qué hace | Consumo observado |
|---|---|---|---|
| API y web | Sí | Busca, descarga, ordena y responde el chat de ayuda | ~120 MB de RAM, imagen de 341 MB |
| SearXNG | No | Suma más fuentes | ~100 MB de RAM, imagen de 408 MB |
| Caché | Incluida | Evita repetir consultas durante 1 hora | Un archivo pequeño |

Cifras medidas el 8 de diciembre de 2026 con Docker en Windows, un solo usuario. No hay prueba de carga.
Siempre hace falta conexión a internet.

## Elegir entorno

| Entorno | Para quién | Necesita | Costo mensual |
|---|---|---|---|
| A. Local con uv | Uso personal, lo más simple | uv | 0 |
| B. Local con Docker | Uso personal con SearXNG | Docker | 0 (revisa la licencia de Docker Desktop en empresas) |
| C. Servidor propio | Usarlo desde varios equipos | Linux con Docker, 2 GB de RAM sugeridos | Electricidad, o un VPS |

## A. Local con uv

1. Instalar uv. En Windows: `winget install --id astral-sh.uv -e`. En Linux o macOS, ver
   [la guía de uv](https://docs.astral.sh/uv/getting-started/installation/). Abre una terminal nueva.
2. Clonar: `git clone https://github.com/vladimiracunadev-create/universal-web-research.git`
3. Entrar: `cd universal-web-research`
4. Instalar: `uv sync --no-dev`
5. Iniciar: `uv run uwr serve`
6. Comprobar: abrir <http://127.0.0.1:8000> y buscar algo.
7. Apagar: `Ctrl+C`.

## B. Local con Docker y SearXNG

1. Instalar y abrir Docker.
2. Clonar y entrar a la carpeta, como en A.
3. Encender en PowerShell:

    ```powershell
    $env:SEARXNG_URL="http://searxng:8080"
    docker compose --profile searxng up -d --build
    ```

    En Linux o macOS:

    ```bash
    SEARXNG_URL=http://searxng:8080 docker compose --profile searxng up -d --build
    ```

4. Comprobar: <http://127.0.0.1:8000/health> responde `{"status":"ok"}`.
5. Ver registros: `docker compose logs -f`
6. Apagar: `docker compose --profile searxng down`

Los contenedores vuelven a encenderse solos cuando arranca Docker, hasta que ejecutes el paso 6.

## C. Servidor propio o VPS

1. Linux con Docker y git.
2. Clonar el repositorio.
3. Crear `.env` con `SEARXNG_URL=http://searxng:8080` y `SEARXNG_SECRET=` seguido de un valor
   aleatorio (`openssl rand -hex 32`).
4. Encender: `docker compose --profile searxng up -d --build`
5. Acceder desde tu equipo por un túnel y abrir <http://127.0.0.1:8000>:

    ```bash
    ssh -L 8000:127.0.0.1:8000 usuario@servidor
    ```

!!! warning
    La aplicación **no tiene contraseña**. No publiques el puerto en internet. Usa un túnel SSH o una
    red privada. Además, los buscadores que consulta SearXNG suelen bloquear más las IP de centros de datos.

Actualizar: `git pull` y repetir el paso 4.

## Costos

El software es MIT y la configuración por defecto **no tiene costo ni pide tarjeta**. Solo pagas si
agregas una API comercial o arriendas un servidor.

| Concepto | Precio de referencia (diciembre 2026) | Fuente consultada |
|---|---|---|
| Mwmbl, Marginalia, SearXNG | 0 (con límites de uso) | |
| Brave Search | ~US$5 por 1.000 consultas, con ~US$5 de crédito mensual | [Brave](https://brave.com/search/api/) |
| Tavily | 1.000 créditos al mes gratis; luego ~US$0,008 por crédito | [Tavily](https://www.tavily.com/pricing) |
| Serper (Google) | ~US$1 por 1.000 consultas en el paquete menor | [Serper](https://serper.dev) |
| VPS pequeño (2 vCPU, 4 GB) | ~€6 al mes | [Hetzner](https://www.hetzner.com/cloud) |

Los precios salen sobre todo de recopilaciones de terceros y cambian: confírmalos en la página oficial
antes de contratar. Con una API comercial, «Investigar» en modo `deep` o `exhaustive` envía varias
variantes de la consulta y gasta más.

## Qué se guarda hoy

![Qué se guarda](assets/datos.svg)

| Dato | Se guarda | Dónde | Cuánto dura |
|---|---|---|---|
| Respuestas de los buscadores | Sí | `~/.cache/universal-web-research/cache.sqlite3` | Válidas 1 hora; el archivo no se limpia solo |
| Lo mismo, en Docker | Sí | Dentro del contenedor, en `/tmp` | Se pierde al recrearlo |
| Historial de búsquedas e informes | **No** | | |
| Texto de las páginas leídas | **No** | | |
| Preguntas al chat de ayuda | **No** | | |

Para conservar hoy un informe, guárdalo desde la terminal:

```bash
uv run uwr research "mi tema" > informe.json
```

## Almacenamiento para históricos (pendiente)

No está implementado. Esta es la propuesta, en orden:

| Etapa | Medio | Cuándo conviene | Espacio estimado |
|---|---|---|---|
| 1 | SQLite en un archivo, con volumen en Docker | Un usuario | ~10 KB por informe: unos 200 MB al año con 50 diarios |
| 2 | SQLite con FTS5 (índice propio) | Buscar en lo ya leído | 1 a 4 GB para 100.000 páginas |
| 3 | PostgreSQL | Varios usuarios o escrituras simultáneas | Según uso; suma un servicio que respaldar |

Los tamaños son estimaciones, no mediciones.

Antes de guardar historial hay que decidir cuánto tiempo se conserva, cómo se borra y cómo se respalda,
porque las consultas pueden revelar información personal. Respaldar SQLite es copiar el archivo con la
aplicación detenida.

## Si algo falla

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| `uv` no se reconoce | Falta instalarlo o reabrir la terminal | Paso A.1 |
| Puerto 8000 ocupado | Otro programa, o los contenedores siguen encendidos | `uv run uwr serve --port 8080` |
| Aviso HTTP 429 | Límite de un buscador | Esperar, o usar clave propia |
| Sin resultados de SearXNG | No se definió `SEARXNG_URL` al encender | Repetir B.3 |
