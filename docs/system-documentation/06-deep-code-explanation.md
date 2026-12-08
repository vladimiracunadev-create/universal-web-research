# 06. Explicación del código

## Arranque

`uwr` apunta a `cli.app` (`pyproject.toml`). `serve` entrega a uvicorn la ruta
`universal_web_research.api.app:app`, en `127.0.0.1` salvo que se indique otro `--host`. La imagen
Docker usa `0.0.0.0` dentro del contenedor y Compose limita la publicación a `127.0.0.1`.

`config.settings` se construye al importar el módulo: cambiar variables exige reiniciar.

La terminal fuerza UTF-8 en la salida (`_utf8`) porque las consolas de Windows usan cp1252.

## Agregación

1. Sin proveedores, devuelve el aviso `No search providers are configured.`
2. Si la consulta es una variante (`expanded=True`), excluye los proveedores con `expand = False`.
3. Los consulta en paralelo con `return_exceptions=True`.
4. De cada error informa solo el tipo o el código HTTP; no incluye la URL ni cabeceras, así que
   las claves no se filtran por los avisos.
5. Intercala los lotes (primero de cada uno, luego segundo de cada uno) para que ningún proveedor
   ocupe todos los primeros lugares.
6. Elimina duplicados por URL normalizada y conserva la primera aparición.

La normalización no unifica `http` con `https`, `www.` con el dominio sin `www`, ni una barra final.

## Planificador y rondas

La primera ronda usa la pregunta y sufijos en inglés (`latest`, `official source`, `analysis`,
`comparison`, `documentation`, `evidence`). Desde la segunda agrega `updated`.

El detalle no obvio: `plan` devuelve lo mismo para cualquier `iteration` mayor que 0, y el motor
descarta lo ya ejecutado. La tercera ronda queda vacía y el ciclo termina. Comprobado con un
proveedor simulado:

| Profundidad | Rondas en `ITERATIONS` | Rondas efectivas máximas | Consultas máximas |
|---|---:|---:|---:|
| `quick` | 1 | 1 | 1 |
| `normal` | 2 | 2 | 6 |
| `deep` | 3 | 2 | 10 |
| `exhaustive` | 5 | 2 | 14 |

Además, si ningún proveedor activo admite variantes (configuración por defecto), solo se ejecuta
la pregunta original: una ronda, una consulta, sea cual sea la profundidad. La interfaz web
siempre pide `quick`.

## Investigación

Por cada consulta, el motor toma como máximo `max_results` URL no vistas, las descarga y:

- si hay texto, guarda el documento como `page`;
- si la descarga o la extracción fallan, agrega el aviso `Fetch failed (Tipo): URL` y, si el
  buscador dio un resumen, guarda el resumen como `snippet`;
- si no hay texto ni resumen, el resultado desaparece.

`seen` registra la URL pedida y `docs` usa la URL final tras redirecciones: dos URL que llevan a la
misma página se descargan dos veces pero aparecen una.

Tras cada ronda se detiene si `coverage` llega a 0,85. La fórmula es
`0,5 * min(1, dominios / 4) + 0,5 * min(1, documentos con 200 caracteres o más / 6)`.

## Descarga

Por cada salto: validar destino, consultar `robots.txt`, pedir en modo flujo, seguir la
redirección a mano o acumular bytes hasta `max_document_bytes`. El límite se aplica sobre los
bytes ya descomprimidos. El tiempo máximo de httpx es por operación, no para la descarga entera.

`RobotsPolicy` solo aplica reglas cuando recibe un `200` de hasta 512.000 bytes. Una redirección,
un `401`, un `403` o un error `5xx` se tratan como «todo permitido» (comprobado con transporte
simulado). El tamaño se revisa después de haber descargado el archivo completo.

## Extracción

| Condición | Método |
|---|---|
| El tipo contiene `pdf` o la URL termina en `.pdf` | pypdf, todas las páginas |
| El tipo contiene `html` | trafilatura, sin enlaces ni imágenes |
| Cualquier otro | Decodificar como UTF-8 |

HTML y texto se decodifican siempre como UTF-8, aunque la página declare otro juego de caracteres:
los acentos salen como carácter de reemplazo. Un tipo binario (por ejemplo, una imagen) se
convierte en texto ilegible que queda marcado como `page`. El título es el del buscador, no el de
la página.

## Ranking

`score = 0,50 relevancia + 0,20 frescura + 0,20 autoridad + 0,10 diversidad`.

| Factor | Cálculo |
|---|---|
| Relevancia | Fracción de palabras de la consulta (3 letras o más, sin palabras vacías) presentes en el título y los primeros 4.000 caracteres |
| Frescura | 0,6 sin fecha; con fecha, decaimiento exponencial anual con mínimo 0,2 |
| Autoridad | 0,95 para `.gov` y `.edu`; 0,85 para `docs.` o `developer.`; 0,65 el resto |
| Diversidad | 1 dividido por la cantidad de documentos del mismo dominio |

Ningún adaptador asigna `published_at`, así que hoy la frescura vale siempre 0,6 y no cambia el
orden. Los empates conservan el orden intercalado, porque la ordenación de Python es estable.

## Adaptadores

| Proveedor | Petición | Particularidad |
|---|---|---|
| Mwmbl | `GET /api/v1/search/?s=` | Texto en segmentos que `_plain` une; no recibe cantidad, se recorta al final |
| Marginalia | `GET /search` con cabecera `API-Key` | Clave `public` compartida, con `429` frecuentes |
| SearXNG | `GET /search?format=json` | Requiere formato `json` activado |
| Brave | `GET` a `api.search.brave.com` | Máximo 20 por consulta |
| Tavily | `POST` a `api.tavily.com` | La clave viaja en el cuerpo JSON |
| Serper | `POST` a `google.serper.dev` | Resultados de Google |

## Chat de ayuda

`sections` parte `manual.md` por encabezados `##` y toma como palabras el título y el comentario
`claves:`. `answer` quita acentos, cuenta coincidencias y devuelve la mejor sección con hasta tres
sugerencias. Sin coincidencias lo admite (`FALLBACK`). Editar el manual cambia las respuestas, y
las pruebas verifican que cada título se encuentre a sí mismo.

## Interfaz web

Una sola página sin bibliotecas. Envía `max_results: 10` y, al investigar, `depth: "quick"`.
No muestra el campo `answer`: solo las fuentes y los avisos.
