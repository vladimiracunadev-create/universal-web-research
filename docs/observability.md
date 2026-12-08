# Observabilidad

!!! note
    Diseño pendiente: la versión actual no emite eventos ni métricas.

## Eventos recomendados

- research.started
- research.completed
- search.provider.started
- search.provider.failed
- fetch.started
- fetch.completed
- fetch.blocked
- extract.failed
- ranking.completed

## Métricas

- latencia total;
- latencia por proveedor;
- URLs descubiertas;
- URLs únicas;
- documentos descargados;
- bytes descargados;
- tasa de errores;
- iteraciones;
- cache hit ratio.

## Correlación

Cada investigación debe incorporar un `research_id` cuando se agregue telemetría distribuida.
