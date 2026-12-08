# Plan en el tiempo

**Meta:** que sea la primera herramienta que se abre para investigar, sin depender de Google.

La independencia se gana por capas: primero usar índices ajenos que no son Google, después medir
qué tan buenos son, y recién entonces indexar lo propio donde de verdad falte cobertura.
No se busca indexar toda la web.

![Plan en el tiempo](assets/plan.svg)

## Fases

| Fase | Cuándo | Versión | Entrega | Se da por cumplida cuando |
|---|---|---|---|---|
| 0 · Base | Diciembre 2026 | 0.2 | Mwmbl, Marginalia y SearXNG, interfaz web, CLI, CI | ✅ Hecha |
| 1 · Medir | Enero – febrero 2027 | 0.3 | 50 preguntas reales (es/en) con fuentes esperadas, comando `uwr eval`, reintentos, clave propia de Marginalia, historial de informes en SQLite ([diseño](despliegue.md)) | Hay una cifra de aciertos en los 10 primeros, por buscador |
| 2 · Índice propio | Marzo – abril 2027 | 0.4 | Proveedor `local` con SQLite FTS5 sobre una lista de sitios elegidos, leídos por sitemap y RSS | 10.000 páginas y mejora medida frente a la fase 1 |
| 3 · Rastreo continuo | Mayo – agosto 2027 | 0.5 | Rastreador incremental con cortesía por dominio, deduplicación de contenido, ranking BM25 | 100.000 páginas actualizadas semanalmente en un equipo doméstico |
| 4 · Respuestas | Septiembre – diciembre 2027 | 0.6 | Síntesis opcional con modelo local (Ollama) citando cada frase, servidor MCP para agentes | Ninguna afirmación sin cita en el conjunto de prueba |
| 5 · Estable | Primer semestre 2028 | 1.0 | Contrato de API y de proveedores congelado, instalación en un paso | Tres meses de uso diario sin cambios incompatibles |

## Qué aprender de cada fork

| Fork | Rol | Qué estudiar | Cuándo |
|---|---|---|---|
| [mwmbl](https://github.com/vladimiracunadev-create/mwmbl) (Python) | Referencia para el índice propio | Formato de índice compacto, cola de rastreo, evaluación de ranking | Fases 1–2 |
| [searxng](https://github.com/vladimiracunadev-create/searxng) (Python) | Amplitud desde el primer día | Adaptadores de motores, manejo de bloqueos y límites | Fase 1 |
| [MarginaliaSearch](https://github.com/vladimiracunadev-create/MarginaliaSearch) (Java) | Referencia avanzada | Rastreo, calidad de documentos, antispam | Fase 3 |

Mwmbl y SearXNG son AGPL-3.0. Este proyecto es MIT: se estudian las ideas y se conversa por HTTP,
**sin copiar código**. Si algún día hace falta copiarlo, primero hay que cambiar la licencia.

## Rutina de gestión

| Frecuencia | Tarea |
|---|---|
| Semanal | Usar la herramienta en preguntas reales y anotar en un issue cada búsqueda que falló |
| Mensual | Revisar PR de Dependabot, sincronizar forks (`gh repo sync vladimiracunadev-create/mwmbl`), repetir la evaluación |
| Por versión | Actualizar CHANGELOG, versión y documentación; publicar release |
| Trimestral | Contrastar este plan con las cifras: seguir, recortar o reordenar |

## Reglas para decidir

- Una función entra si mejora una pregunta que falló de verdad.
- Si en la fase 2 el índice propio no mejora la medición, no se avanza a la 3: se amplían fuentes en SearXNG.
- Las preguntas fallidas son el insumo principal: alimentan la lista de sitios a indexar.
- Las fechas son una intención de un proyecto de una persona, no un compromiso.
