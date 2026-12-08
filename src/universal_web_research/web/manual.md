# Manual de uso

Este texto es el manual y también lo que responde el chat de ayuda de la web.
Cada título `##` es una pregunta y la línea `claves:` lista palabras con las que se puede preguntar.

## ¿Cómo busco algo?

<!-- claves: buscar busco busqueda empezar usar uso funciona pagina web consulta escribir primeros pasos -->

Escribe tu consulta en el cuadro y pulsa «Buscar». Verás enlaces ordenados, cada uno con el buscador que lo entregó.

Funciona mejor con pocas palabras clave que con una pregunta larga.

## ¿Qué diferencia hay entre Buscar e Investigar?

<!-- claves: diferencia investigar boton botones modo profundidad leer paginas lento demora tarda -->

«Buscar» muestra los resultados de los buscadores sin abrir las páginas, y es rápido.

«Investigar» además descarga y lee las páginas, así que tarda más.

## ¿Qué significan «página leída» y «resumen del buscador»?

<!-- claves: significa pagina leida resumen evidencia snippet fuente confiar -->

«Página leída»: el programa abrió la página y el texto viene de ella.

«Resumen del buscador»: no la abrió (porque usaste «Buscar» o porque la descarga falló). Abre el enlace antes de dar algo por cierto.

## ¿Qué es el puntaje de cada resultado?

<!-- claves: puntaje score orden ranking relevancia primero numero -->

Es una estimación sencilla según las palabras que coinciden, la fecha, el tipo de sitio y la variedad de fuentes. No mide si algo es verdad y muchos resultados empatan.

## No encuentro lo que busco, ¿qué hago?

<!-- claves: encuentro nada vacio sin resultados malos pocos mejorar espanol ingles -->

- Usa menos palabras.
- Prueba la misma búsqueda en inglés.
- Activa tu propio SearXNG para sumar más fuentes.

Los índices independientes son mucho más pequeños que Google, sobre todo en español y en noticias recientes.

## ¿Qué significa el aviso «HTTP 429» o «failed»?

<!-- claves: aviso error 429 failed fallo marginalia advertencia limite triangulo -->

Un buscador o una página no respondió. Los demás resultados siguen siendo válidos.

429 significa «demasiadas consultas». Es habitual en Marginalia con la clave compartida `public`: puedes pedir una propia y ponerla en `MARGINALIA_API_KEY`.

## ¿Usa Google?

<!-- claves: google usa buscadores proveedores motores fuentes mwmbl serper independiente -->

No por defecto. Consulta Mwmbl y Marginalia, que tienen índice propio, y tu SearXNG si lo configuras.

Serper entrega resultados de Google y solo se usa si lo nombras en `SEARCH_PROVIDERS`.

## ¿Es privado?

<!-- claves: privado privacidad anonimo datos guarda historial seguro consultas -->

No es anónimo. Tu consulta viaja a cada buscador activo y tu equipo visita las páginas que «Investigar» descarga.

Las respuestas de los buscadores se guardan una hora en tu carpeta de usuario. Las preguntas a este chat no salen de tu equipo.

## ¿Cómo inicio y detengo el servidor?

<!-- claves: inicio iniciar arrancar levantar encender servidor detener parar apagar cerrar ejecutar correr comando -->

En la carpeta del proyecto:

- Instalar: `uv sync --no-dev`
- Iniciar: `uv run uwr serve`
- Abrir en el navegador: `http://127.0.0.1:8000`
- Detener: `Ctrl+C` en la terminal

## ¿Cómo instalo uv?

<!-- claves: instalo instalar instalacion uv pip python requisitos winget -->

En Windows: `winget install --id astral-sh.uv -e`

En Linux o macOS sigue la guía de docs.astral.sh/uv. El proyecto usa uv, no pip.

## ¿Cómo cambio el puerto o uso otro equipo de la red?

<!-- claves: puerto port ocupado 8000 red lan otro equipo celular exponer remoto -->

Otro puerto: `uv run uwr serve --port 8080`

El servidor solo atiende a tu equipo. No tiene contraseña, así que no conviene abrirlo a una red.

## ¿Cómo activo SearXNG?

<!-- claves: searxng docker activar mas resultados metabuscador contenedor -->

Con Docker abierto, en PowerShell:

- `$env:SEARXNG_URL="http://searxng:8080"`
- `docker compose --profile searxng up -d --build`

Eso levanta el buscador completo en `http://127.0.0.1:8000`. Se detiene con `docker compose --profile searxng down`.

## ¿Cómo configuro claves y opciones?

<!-- claves: configurar configuro claves clave api key env opciones ajustes brave tavily -->

Copia `.env.example` como `.env` en la carpeta donde ejecutas el programa y completa lo que necesites. Ninguna clave es obligatoria. Reinicia el servidor después.

## ¿Se puede usar desde la terminal, la API o Claude?

<!-- claves: terminal consola cli api json programar integrar claude skill agente -->

- Terminal: `uv run uwr search "consulta"` o `uv run uwr research "consulta"`
- API: documentación en `http://127.0.0.1:8000/docs`
- Claude Code: skill `buscar-web` y agente `investigador-web`, incluidos en el repositorio
