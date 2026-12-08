# Documentación de sistema: Universal Web Research

Motor local de búsqueda e investigación web: consulta buscadores de terceros, descarga páginas y
devuelve evidencia ordenada con su fuente. No usa modelos de lenguaje.

| Dato | Valor |
|---|---|
| Versión analizada | 0.2.0 (`pyproject.toml`), con cambios «Unreleased» en `CHANGELOG.md` |
| Commit analizado | `220e0ca` (rama `main`) |
| Fecha del análisis | 8 de diciembre de 2026 |
| Público | Quien desarrolla, opera, audita o decide sobre el proyecto |
| Madurez declarada | Alfa |

## Contenido

| Documento | Tema | Estado | PDF |
|---|---|---|---|
| [01](01-system-overview.md) | Visión general | Completo | [PDF](pdf/01-system-overview.pdf) |
| [02](02-installation-and-execution.md) | Instalación y ejecución | Completo, Docker sin reconstruir | [PDF](pdf/02-installation-and-execution.pdf) |
| [03](03-architecture.md) | Arquitectura | Completo | [PDF](pdf/03-architecture.pdf) |
| [04](04-code-map.md) | Mapa del código | Completo | [PDF](pdf/04-code-map.pdf) |
| [05](05-technical-reference.md) | Referencia técnica | Completo | [PDF](pdf/05-technical-reference.pdf) |
| [06](06-deep-code-explanation.md) | Explicación del código | Completo | [PDF](pdf/06-deep-code-explanation.pdf) |
| [07](07-database.md) | Persistencia | Completo | [PDF](pdf/07-database.pdf) |
| [08](08-data-flow.md) | Flujo de datos | Completo | [PDF](pdf/08-data-flow.pdf) |
| [09](09-apis-and-integrations.md) | API e integraciones | Completo, servicios externos sin probar | [PDF](pdf/09-apis-and-integrations.pdf) |
| [10](10-configuration.md) | Configuración | Completo | [PDF](pdf/10-configuration.pdf) |
| [11](11-security.md) | Seguridad | Revisión de código, sin pentest | [PDF](pdf/11-security.pdf) |
| [12](12-testing-and-quality.md) | Pruebas y calidad | Completo | [PDF](pdf/12-testing-and-quality.pdf) |
| [13](13-deployment-and-operations.md) | Despliegue y operación | Completo | [PDF](pdf/13-deployment-and-operations.pdf) |
| [14](14-troubleshooting.md) | Solución de problemas | Completo | [PDF](pdf/14-troubleshooting.pdf) |
| [15](15-risks-and-technical-debt.md) | Riesgos y deuda técnica | Completo | [PDF](pdf/15-risks-and-technical-debt.pdf) |
| [16](16-glossary.md) | Glosario | Completo | [PDF](pdf/16-glossary.pdf) |
| [17](17-executive-summary.md) | Resumen ejecutivo | Completo | [PDF](pdf/17-executive-summary.pdf) |
| [18](18-new-developer-guide.md) | Guía de incorporación | Completo | [PDF](pdf/18-new-developer-guide.pdf) |
| [19](19-traceability-matrix.md) | Matriz de trazabilidad | Completo | [PDF](pdf/19-traceability-matrix.pdf) |

Todo en un solo archivo: [PDF consolidado](pdf/universal-web-research-completo.pdf).

## Convenciones

Una afirmación sin marca está comprobada en el código o mediante una ejecución, y cita el archivo
o símbolo. Las rutas de código sin prefijo son relativas a `src/universal_web_research/`.

| Marca | Significado |
|---|---|
| `INFERENCIA` | Conclusión razonada, no literal |
| `REQUIERE VALIDACIÓN` | Depende de servicios externos, de otra máquina o de una decisión humana |
| `NO DOCUMENTADO EN EL REPOSITORIO` | Está en el código y ninguna otra página lo explica |
| `NO IDENTIFICADO` | Se buscó y no hay evidencia |

## Pendiente de validar

- No se consultó ningún buscador real ni se descargó ninguna página: las comprobaciones usaron
  respuestas simuladas.
- No se reconstruyó la imagen Docker ni se tocaron los contenedores que estaban encendidos.
- Las cifras de memoria, tamaño de imagen y precios son las que declara `docs/despliegue.md`;
  no se midieron aquí.
- No hubo pruebas en Linux ni macOS, ni de la interfaz web en un navegador.
- No existe índice propio, historial, autenticación ni pruebas de carga.

## Cómo regenerar los PDF

Los Markdown son la única fuente. Ver [13, regeneración](13-deployment-and-operations.md#regenerar-los-pdf).
