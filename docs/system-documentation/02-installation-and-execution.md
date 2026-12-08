# 02. Instalación y ejecución

## Requisitos

| Requisito | Detalle | Evidencia |
|---|---|---|
| uv | El proyecto usa uv, no pip | `uv.lock`, `Dockerfile`, `ci.yml` |
| Python 3.12 o superior | CI prueba 3.12 y 3.13 | `pyproject.toml`, `ci.yml` |
| Internet | Para buscar y descargar | `providers/`, `fetch/` |
| Docker con Compose | Opcional, para SearXNG | `docker-compose.yml` |

## Con uv

```bash
git clone https://github.com/vladimiracunadev-create/universal-web-research.git
cd universal-web-research
uv sync --no-dev
uv run uwr serve
```

Abrir `http://127.0.0.1:8000`. Se detiene con `Ctrl+C`. Ninguna configuración es obligatoria.

| Orden | Efecto |
|---|---|
| `uv run uwr search "consulta" --max-results 10 --json` | Resultados en JSON |
| `uv run uwr research "consulta" --depth quick` | Evidencia en JSON |
| `uv run uwr serve --port 8080` | Otro puerto |

Los límites de `--max-results` (1 a 50) y de longitud de la consulta los valida Pydantic. Fuera de
rango, la terminal muestra una traza `ValidationError` en lugar de un mensaje breve.

## Con Docker

```bash
docker compose up -d --build
```

Con SearXNG, definiendo antes la dirección interna:

```bash
SEARXNG_URL=http://searxng:8080 docker compose --profile searxng up -d --build
```

En PowerShell: `$env:SEARXNG_URL="http://searxng:8080"` y luego el mismo `docker compose`.

Los puertos 8000 (aplicación) y 8888 (SearXNG) se publican solo en `127.0.0.1`. Los servicios
tienen `restart: unless-stopped`: vuelven a encenderse con Docker hasta ejecutar
`docker compose --profile searxng down`.

## Instalación como herramienta global

```bash
uv tool install git+https://github.com/vladimiracunadev-create/universal-web-research
```

`REQUIERE VALIDACIÓN`: no se ejecutó durante este análisis.

## Qué no viene en el clon

El `.gitignore` excluye, entre otros, `.env`, `.venv/`, `site/`, `.data/` y `MANIFEST.json`.
Ninguno es necesario para ejecutar: `uv sync` crea el entorno y la caché se crea sola en la carpeta
del usuario (ver [persistencia](07-database.md)).

El archivo `.env` se lee desde la carpeta **donde se ejecuta** el programa, no desde la del
paquete (`config.py`, `env_file=".env"`).

## Comprobación

```bash
uv sync
uv run pytest -q
```

Resultado obtenido en Windows 11 durante el análisis: 36 pruebas aprobadas.
