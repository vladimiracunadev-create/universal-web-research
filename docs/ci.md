# Integración continua

| Flujo | Cuándo | Qué hace |
|---|---|---|
| `ci.yml` | Push a `main` y PR | ruff, mypy, pytest y documentación en Python 3.12 y 3.13; construye la imagen |
| `codeql.yml` | Push, PR y cada lunes | Análisis de seguridad |
| `pages.yml` | Cambios en portada o documentación | Publica la portada en `/` y la documentación en `/docs/` |
| Dependabot | Mensual | Propone actualizaciones de uv, Actions y Docker |

Las acciones están fijadas por SHA. La versión de Python de la imagen se sube a la vez que la matriz de CI.
