# 01. Visión general

## Qué es

Un programa en Python que recibe una pregunta, la envía a uno o varios buscadores, junta los
resultados sin duplicados, los ordena y los devuelve indicando de dónde salió cada uno. En el modo
de investigación además descarga las páginas, extrae su texto y arma un resumen hecho de extractos.

Se usa de tres formas, todas sobre el mismo motor (`research/engine.py`, clase `ResearchEngine`):
terminal (`uwr`), API HTTP y página web local.

## Capacidades

| Capacidad | Entrada | Resultado |
|---|---|---|
| Buscar | `uwr search`, `POST /v1/search`, botón «Buscar» | Resultados ordenados, sin abrir páginas |
| Investigar | `uwr research`, `POST /v1/research`, botón «Investigar» | Páginas leídas, fuentes y resumen extractivo |
| Ayuda de uso | `POST /v1/help`, botón «Ayuda» | Sección del manual que mejor coincide |
| Salud | `GET /health` | `{"status": "ok"}` |

## Decisiones que definen el producto

| Decisión | Motivo | Costo |
|---|---|---|
| Proveedores intercambiables (`SearchProvider`) | No depender de un buscador | El modelo común solo guarda título, URL, resumen y fecha |
| Por defecto, índices independientes; Serper solo si se nombra | Serper entrega resultados de Google | Menor cobertura |
| Cada fuente dice `page` o `snippet` | No presentar un resumen ajeno como página leída | El usuario debe interpretar la marca |
| Síntesis sin modelo de lenguaje | No fingir que hay uno (`research/synthesizer.py`) | No redacta respuestas |
| Servicios comunitarios reciben solo la pregunta original (`expand = False`) | Cargarlos poco | Sin proveedores comerciales, todas las profundidades hacen una consulta |

## Propiedades que conviene proteger

- Un proveedor o una página que fallan no tumban la respuesta: quedan como `warnings`.
- Cada redirección se vuelve a validar antes de seguirla (`fetch/fetcher.py`).
- La interfaz web inserta el contenido externo solo con `textContent` (`web/index.html`).
- La instalación es reproducible: `uv.lock` y acciones de CI fijadas por SHA.
- Funciona sin cuentas ni claves.

## Para una persona no técnica

Piense en un ayudante de biblioteca. Usted le hace una pregunta. Él consulta varios catálogos que
pertenecen a otras personas, junta las fichas, quita las repetidas y las ordena. Si le pide
investigar, va a las estanterías, abre cada libro, copia algunos párrafos y le dice de qué libro
salió cada uno. Si no pudo abrir un libro, le entrega la ficha del catálogo y se lo advierte.

El ayudante no opina ni redacta: copia y cita. No lleva un historial que usted pueda consultar,
aunque guarda un cuaderno de apuntes con las respuestas de los catálogos y deja de usar cada
apunte después de una hora.

### Limitaciones, sin adornos

- Los catálogos que consulta son mucho más pequeños que Google, sobre todo en español.
- No tiene catálogo propio.
- El orden de los resultados es una regla sencilla; no dice qué es verdad.
- No es anónimo: los buscadores y los sitios ven la conexión desde su equipo.
- No tiene contraseña: está pensado para usarse solo en su propio computador.

Siguiente lectura: [arquitectura](03-architecture.md) o [glosario](16-glossary.md).
