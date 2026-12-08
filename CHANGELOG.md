# Changelog

## Unreleased

### Added

- Landing page, SVG diagrams, application documentation and system documentation.
- User guide with screenshots and a deployment, cost and storage guide.
- User manual and help chat in the web interface (`POST /v1/help`).
- Claude Code skill `buscar-web` and agent `investigador-web`.
- `uwr search --json`.

### Changed

- The search cache now lives in the user's home folder.
- The project uses uv instead of pip: `uv.lock`, CI, Docker and docs.

## 0.2.0 - 2026-12-08

Primera versión pública.

### Added

- Mwmbl, Marginalia and SearXNG providers; search works without API keys.
- `uwr search`, `uwr serve`, `POST /v1/search` and a local web interface.
- `evidence` field (`page` / `snippet`) and snippet fallback when a download fails.
- Search cache with TTL (the SQLite cache existed but was never used).
- SearXNG compose profile, CodeQL, Pages and Dependabot.

### Fixed

- Lint and type errors that would have failed CI.
- CGNAT addresses were not blocked by the fetcher.
- Docker published the API on every network interface and ran as root.
- License text was truncated.

## 0.1.0 - 2026-09-12

### Added

- FastAPI research endpoint.
- Typer CLI.
- Multi-provider search abstraction.
- Brave, Tavily, Serper and Mock providers.
- URL deduplication.
- Safe async fetcher.
- HTML/PDF/text extraction.
- Heuristic ranking.
- Iterative research engine.
- SQLite cache.
- Documentation website.
- CI workflow.
