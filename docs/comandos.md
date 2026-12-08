# Comandos

## Aplicación

| Comando | Hace |
|---|---|
| `uv sync --no-dev` | Instala |
| `uv run uwr serve [--port 8080]` | Web y API en local |
| `uv run uwr search "consulta" [--max-results 10] [--json]` | Enlaces ordenados |
| `uv run uwr research "consulta" [--depth quick] [--max-results 12]` | Lee páginas y entrega JSON |
| `uv run uwr --help` | Ayuda |

`--depth` acepta `quick`, `normal`, `deep` y `exhaustive`.

## Docker

| Comando | Hace |
|---|---|
| `docker compose up -d --build` | Solo la aplicación |
| `docker compose --profile searxng up -d --build` | Con SearXNG (requiere `SEARXNG_URL`) |
| `docker compose logs -f` | Registros |
| `docker compose --profile searxng down` | Apaga todo |

## Desarrollo

| Comando | Hace |
|---|---|
| `uv sync` | Instala con herramientas |
| `uv run ruff check .` y `uv run ruff format --check .` | Estilo |
| `uv run mypy src` | Tipos |
| `uv run pytest` | Pruebas |
| `uv run mkdocs serve` | Documentación en local |
| `uv add <paquete>` | Agrega una dependencia |
