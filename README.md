<div align="center">

# 🌐 Universal Web Research

### Busca e investiga en la web sin depender de Google, con la fuente de cada resultado a la vista

Motor local y extensible: consulta índices independientes, descarga las páginas respetando `robots.txt`
y entrega la evidencia ordenada y citada. **Funciona sin cuentas ni claves de API.**

[![CI](https://github.com/vladimiracunadev-create/universal-web-research/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/vladimiracunadev-create/universal-web-research/actions/workflows/ci.yml)
[![CodeQL](https://github.com/vladimiracunadev-create/universal-web-research/actions/workflows/codeql.yml/badge.svg?branch=main)](https://github.com/vladimiracunadev-create/universal-web-research/actions/workflows/codeql.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-0.2.0-8957e5?logo=github)](CHANGELOG.md)
[![Python 3.12+](https://img.shields.io/badge/python-3.12+-3776AB?logo=python&logoColor=white)](pyproject.toml)
[![Sin claves](https://img.shields.io/badge/claves_de_API-opcionales-2da44e)](docs/providers.md)
[![Madurez](https://img.shields.io/badge/madurez-alfa-bf8700)](docs/roadmap.md)
[![Made in Chile](https://img.shields.io/badge/made_in-Chile-d52b1e)](https://github.com/vladimiracunadev-create)

[**🌐 Sitio del proyecto**](https://vladimiracunadev-create.github.io/universal-web-research/) · [**📘 Manual con pantallas**](docs/guia.md) · [**🚀 Inicio rápido**](#-inicio-rápido) · [**🔎 Buscadores**](#-de-dónde-salen-los-resultados) · [**⚠️ Límites**](#️-límites-honestos) · [**🗺️ Plan**](docs/roadmap.md) · [**🤝 Contribuir**](CONTRIBUTING.md)

![Interfaz web local mostrando resultados de Mwmbl y SearXNG, y el aviso de que Marginalia respondió HTTP 429](docs/assets/02-buscar.png)

</div>

---

## 🚀 Inicio rápido

Requiere [uv](https://docs.astral.sh/uv/getting-started/installation/). El proyecto usa **uv, no pip**:
uv crea el entorno, instala las versiones fijadas en `uv.lock` y consigue Python 3.12+ si falta.

```bash
git clone https://github.com/vladimiracunadev-create/universal-web-research.git
cd universal-web-research
uv sync --no-dev
```

| Quiero… | Comando |
|---|---|
| Ver enlaces ordenados | `uv run uwr search "podman alternative to docker"` |
| Leer las páginas y obtener evidencia en JSON | `uv run uwr research "static site generators" --depth quick` |
| Usar la interfaz web en `http://127.0.0.1:8000` | `uv run uwr serve` |
| Sumar mi propio SearXNG (con Docker) | `SEARXNG_URL=http://searxng:8080 docker compose --profile searxng up -d --build` |

En PowerShell, para la última fila: `$env:SEARXNG_URL="http://searxng:8080"` y luego `docker compose --profile searxng up -d --build`.

Paso a paso por entorno, arquitectura, costos y qué se guarda: [Puesta en marcha](docs/despliegue.md).

## 💬 Ayuda dentro de la web

El botón **Ayuda** abre un chat que responde cómo usar el buscador con el [manual de uso](src/universal_web_research/web/manual.md).
No usa inteligencia artificial: elige la sección que mejor coincide, y si no la encuentra lo dice.
Para cambiar o agregar respuestas se edita solo el manual.

## 🤖 Usarlo desde Claude Code

| Pieza | Para qué |
|---|---|
| Skill [`buscar-web`](.claude/skills/buscar-web/SKILL.md) | Pides «busca con mi buscador…» y Claude usa `uwr` citando fuentes |
| Agente [`investigador-web`](.claude/agents/investigador-web.md) | Le delegas una pregunta y devuelve un informe con citas |

Al abrir Claude Code en este repositorio ya están disponibles. Para tenerlos en cualquier carpeta (PowerShell):

```powershell
uv tool install git+https://github.com/vladimiracunadev-create/universal-web-research
```

```powershell
New-Item -ItemType Directory -Force $HOME/.claude/skills, $HOME/.claude/agents
```

```powershell
Copy-Item -Recurse -Force .claude/skills/buscar-web $HOME/.claude/skills/
```

```powershell
Copy-Item -Force .claude/agents/investigador-web.md $HOME/.claude/agents/
```

## 🔎 De dónde salen los resultados

| Buscador | Índice | Clave | Se usa por defecto |
|---|---|---|---|
| [Mwmbl](https://mwmbl.org) | Propio, sin ánimo de lucro | No | ✅ |
| [Marginalia](https://marginalia.nu) | Propio, web de texto | Clave compartida `public` | ✅ |
| [SearXNG](https://docs.searxng.org) | Metabuscador que alojas tú | No | Si defines `SEARXNG_URL` |
| Brave Search | Propio, comercial | Sí | Si hay clave |
| Tavily | Comercial | Sí | Si hay clave |
| Serper | **Resultados de Google** | Sí | ❌ Solo si lo pides |

La configuración de SearXNG incluida deja fuera Google y Startpage. Detalle en [Proveedores](docs/providers.md).

## 🧭 Cómo funciona

```mermaid
flowchart LR
    U[👤 Pregunta] --> A[🔀 Agregador<br/>+ caché]
    A --> M[Mwmbl]
    A --> G[Marginalia]
    A --> S[SearXNG]
    M --> D[Fusión sin duplicados]
    G --> D
    S --> D
    D --> F[🛡️ Descarga segura]
    F --> E[Extracción HTML/PDF]
    E --> R[Ranking explicable]
    R --> C[📋 Evidencia citada]
    F -. falla .-> N[Resumen del buscador<br/>marcado como tal] --> R
```

- **Evidencia etiquetada:** cada fuente dice si se leyó la página (`page`) o solo el resumen del buscador (`snippet`).
- **Falla suave:** si un buscador o una página fallan, los demás continúan y el aviso queda en la respuesta.
- **Cuidado con los servicios comunitarios:** reciben solo tu pregunta original, nunca variantes automáticas, y las respuestas se guardan en caché una hora.
- **Descarga defensiva:** solo HTTP(S) hacia direcciones públicas, redirecciones revalidadas, límite de tamaño y `robots.txt`.

## ⚠️ Límites honestos

- **No reemplaza a Google en cobertura.** Los índices independientes son mucho más pequeños, sobre todo en español, noticias recientes y compras.
- **Todavía no tiene índice propio.** Hoy consulta índices de terceros; construir el propio es la [fase 2 del plan](docs/roadmap.md).
- **No redacta respuestas.** La síntesis es extractiva: junta extractos con su fuente. No hay un modelo de lenguaje.
- **No es anónimo.** Tu consulta viaja a cada buscador activo y tu IP visita cada página descargada.
- **La clave `public` de Marginalia se agota con facilidad** (HTTP 429). Puedes [pedir una propia](https://about.marginalia-search.com/article/api/).
- **El ranking es una heurística simple** y a menudo empata resultados. Aún no hay una medición de calidad.

## 📖 Documentación

[**Manual de usuario**](docs/guia.md) · [**Puesta en marcha, costos y almacenamiento**](docs/despliegue.md) · [Preguntas frecuentes](src/universal_web_research/web/manual.md) · [Arquitectura](docs/architecture.md) · [API](docs/api.md) · [Proveedores](docs/providers.md) · [Ranking](docs/ranking.md) · [Seguridad](docs/security.md) · [Operaciones](docs/operations.md) · [Plan](docs/roadmap.md) · [Decisiones](docs/adr/README.md)

## 🧪 Desarrollo

```bash
uv sync
uv run ruff check .
uv run mypy src
uv run pytest
```

## 📄 Licencia

[MIT](LICENSE) © 2026 Vladimir Acuña. Mwmbl, SearXNG y Marginalia son proyectos independientes con sus propias licencias;
este repositorio **no incluye su código**, solo conversa con ellos por HTTP.
