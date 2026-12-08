# 17. Resumen ejecutivo

## Qué se tiene

Una herramienta alfa, pequeña y ordenada, que permite buscar e investigar en la web sin depender
de Google, mostrando la fuente de cada dato. Corre en el equipo del usuario, no exige cuentas ni
pagos y tiene licencia MIT.

## Valoración

| Aspecto | Estado |
|---|---|
| Uso personal y local | Utilizable, con las salvedades de abajo |
| Calidad del código | Buena: revisiones automáticas en verde, 36 pruebas |
| Calidad de los resultados | Sin medir; los catálogos disponibles son mucho menores que Google |
| Uso compartido o público | **No apto**: sin contraseña ni límites |
| Dependencia | Alta respecto de buscadores de terceros |
| Mantenimiento | Proyecto de una persona, según `docs/roadmap.md` |

## Fortalezas

- Honestidad del producto: distingue lo leído de lo resumido y no inventa respuestas.
- Cambiar de buscador es sencillo.
- Cuidado razonable al descargar contenido de internet.

## Lo que conviene resolver

El esfuerzo es una estimación (`INFERENCIA`) para una persona que conozca el código.

| Prioridad | Acción | Por qué | Esfuerzo |
|---:|---|---|---|
| 1 | Respetar `robots.txt` también ante redirecciones y errores | Cortesía con los sitios y reputación | Medio día |
| 2 | Leer correctamente los acentos y descartar archivos binarios | Calidad de la evidencia en español | Medio día |
| 3 | Probar el descargador y la API | Protege la parte más delicada | 1 a 2 días |
| 4 | Hacer que las profundidades altas cumplan lo que prometen, o retirarlas | Expectativas y costo | 1 día |
| 5 | Medir la calidad de los resultados (planificado para 0.3) | Decidir con datos si construir índice propio | 1 a 2 semanas |
| 6 | Autenticación y límites | Solo si se va a compartir | 2 a 4 días |

## Decisiones pendientes

- ¿Se usará más allá del equipo propio?
- ¿Se guardará historial? Implica definir retención y privacidad.
- ¿Se pagará una API comercial para mejorar cobertura?
- ¿Debe publicarse en el sitio público el detalle de riesgos de esta documentación?

## Costo

La configuración por defecto no tiene costo de licencias. Los precios de referencia de las opciones
pagadas están en [puesta en marcha](../despliegue.md) y deben confirmarse con cada proveedor.
