# Manual de usuario

Recorrido con pantallas reales del sistema funcionando (versión 0.2.0, con SearXNG activado).
Para dudas puntuales están las [preguntas frecuentes](manual.md), las mismas que responde el chat de ayuda.

## 1. Encender

Con uv:

```bash
uv sync --no-dev
uv run uwr serve
```

O completo, con SearXNG y Docker abierto (PowerShell):

```powershell
$env:SEARXNG_URL="http://searxng:8080"
docker compose --profile searxng up -d --build
```

Luego abre <http://127.0.0.1:8000>.

![Pantalla de inicio con el cuadro de búsqueda y los botones Buscar e Investigar](assets/01-inicio.png)

## 2. Buscar

Escribe pocas palabras clave y pulsa **Buscar**. Cada resultado indica qué buscador lo entregó.
Las líneas con ⚠ avisan qué no respondió: aquí Marginalia devolvió HTTP 429 y el resto siguió.

![Diez resultados de SearXNG y Mwmbl para una consulta sobre Podman, con el aviso de Marginalia](assets/02-buscar.png)

## 3. Investigar

**Investigar** además abre las páginas. Fíjate en «página leída»; las que no se pudieron descargar
quedan avisadas arriba.

![Resultados marcados como página leída y avisos de dos descargas fallidas](assets/03-investigar.png)

## 4. Pedir ayuda

El botón **Ayuda** responde cómo usar el sistema. No busca en la web ni usa inteligencia artificial.

![Chat de ayuda explicando cómo iniciar y detener el servidor](assets/04-ayuda.png)

## 5. Usar la API

En <http://127.0.0.1:8000/docs> se pueden probar las operaciones. Detalle en [API](api.md).

![Documentación interactiva de la API con las operaciones disponibles](assets/05-api.png)

## 6. Apagar

Si lo encendiste con uv, pulsa `Ctrl+C` en la terminal. Con Docker:

```bash
docker compose --profile searxng down
```
