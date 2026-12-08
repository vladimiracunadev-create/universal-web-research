# Ranking

El ranking es deliberadamente transparente.

```text
score =
  relevance * 0.50 +
  freshness * 0.20 +
  authority * 0.20 +
  diversity * 0.10
```

## Relevancia

Coincidencia simple de términos (sin palabras vacías) entre la consulta, el título y los primeros
4.000 caracteres del contenido; en `/v1/search`, el resumen del buscador.

Con consultas cortas muchos resultados empatan. En ese caso se conserva el orden intercalado
entre proveedores.

## Freshness

Si existe fecha, los documentos recientes reciben mayor ponderación. La ausencia de fecha no implica falsedad.

Hoy ningún proveedor entrega fecha, así que este factor vale lo mismo para todos los resultados.

## Authority

Heurística base por dominio:

- documentación oficial y dominios institucionales;
- dominios gubernamentales y educativos;
- otros sitios.

No constituye un juicio definitivo de veracidad.

## Diversidad

Penaliza la concentración excesiva en un mismo host.
