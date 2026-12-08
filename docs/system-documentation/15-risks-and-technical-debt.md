# 15. Riesgos y deuda técnica

Informativo: nada se corrigió. Severidad e impacto suponen el uso previsto (local, un usuario);
si el servicio se comparte, R3 a R5 suben a alta.

## Resumen

| Id | Hallazgo | Severidad | Probabilidad | Prioridad |
|---|---|---|---|---:|
| R1 | `robots.txt` permisivo ante redirección o error | Media | Alta | 1 |
| R2 | `deep` y `exhaustive` no pasan de dos rondas | Media | Segura con proveedores comerciales | 2 |
| R3 | Sin presupuesto total por investigación | Media | Baja | 3 |
| R4 | Trabajo bloqueante dentro del bucle asíncrono | Media | Media | 4 |
| R5 | API sin autenticación ni validación de `Host` | Media | Baja | 5 |
| R6 | *DNS rebinding* en el descargador | Media | Baja | 6 |
| R7 | Juego de caracteres ignorado y binarios marcados como `page` | Media | Alta en sitios no UTF-8 | 2 |
| R8 | Frescura constante en el ranking | Baja | Segura | 7 |
| R9 | `robots.txt` se descarga entero antes de medirlo | Baja | Baja | 8 |
| R10 | La caché nunca se limpia y guarda consultas en claro | Baja | Segura | 7 |
| R11 | `APP_ENV` y `LOG_LEVEL` sin efecto; sin registros propios | Baja | Segura | 8 |
| R12 | Pruebas escasas en descargador, API y terminal | Media | Alta | 3 |
| R13 | Imágenes sin versión exacta y sin `HEALTHCHECK` | Baja | Media | 9 |
| R14 | La terminal muestra trazas ante entradas inválidas | Baja | Media | 9 |
| R15 | Documentación que no coincide con el código | Baja | Segura | 6 |

## Detalle

| Id | Evidencia y ubicación | Impacto | Recomendación |
|---|---|---|---|
| R1 | `fetch/robots.py`: solo un `200` crea reglas; el cliente no sigue redirecciones | Se descargan páginas que el sitio pide no visitar | Seguir redirecciones revalidadas y negar ante `5xx` (criterio de RFC 9309) |
| R2 | `research/planner.py` e `ITERATIONS`; comprobado: máximo 2 rondas | Las opciones prometen más de lo que hacen | Variar las consultas por ronda o reducir las opciones |
| R3 | `research/engine.py`: hasta 14 consultas por 50 resultados, 700 intentos de descarga | Tiempo, ancho de banda y cuota | Tope total de descargas y plazo global |
| R4 | `getaddrinfo`, `sqlite3`, trafilatura y pypdf síncronos | Un documento pesado detiene todo el servidor | Ejecutarlos en hilos o procesos y limitar páginas de PDF |
| R5 | `api/app.py` sin middleware | Uso de la API local desde fuera de lo previsto | `TrustedHostMiddleware` y, si se comparte, autenticación |
| R6 | `fetch/safety.py` valida y httpx vuelve a resolver | Acceso a red interna en un escenario adverso | Conectar a la IP validada o filtrar la salida en la red |
| R7 | `extract/extractor.py` decodifica como UTF-8 | Evidencia ilegible presentada como leída | Respetar el juego declarado y aceptar solo texto, HTML y PDF |
| R8 | Ningún adaptador asigna `published_at` | El 20 % del puntaje no distingue nada | Leer la fecha o quitar el factor |
| R9 | `fetch/robots.py` usa `client.get` y mide después | Memoria | Leer en flujo con límite |
| R10 | `storage/cache.py` no tiene borrado | Crecimiento y privacidad | Purgar vencidas |
| R11 | Búsqueda en `src` sin lecturas ni `logging` | Configuración engañosa y diagnóstico difícil | Implementar o quitar |
| R12 | Cobertura medida, ver [pruebas](12-testing-and-quality.md) | Regresiones de seguridad sin detectar | Pruebas con transporte simulado |
| R13 | `docker-compose.yml`, `Dockerfile` | Cambios inesperados | Fijar versiones o digest |
| R14 | `cli.py` no captura `ValidationError` | Mensaje confuso | Validar en las opciones |
| R15 | Ver tabla siguiente | Decisiones sobre datos erróneos | Corregir los textos |

## Documentación frente a código

| Texto | Dice | El código |
|---|---|---|
| `docs/operations.md` | `LOG_LEVEL` fija el nivel de registro | No se usa |
| `docs/ranking.md` | Los documentos recientes puntúan más si hay fecha | Ningún proveedor entrega fecha |
| `SECURITY.md` | Respeto básico de `robots.txt` | Permisivo ante redirección y errores |
| `docs/pruebas.md` | Lista lo no cubierto | Omite descargador, `robots.txt`, API y terminal |

## Otras deudas menores

- La versión está repetida en varios archivos.
- `normalize_url` no unifica `http` y `https`, `www` ni la barra final.
- Un proveedor mal escrito se ignora sin aviso.
- Un resultado sin texto ni resumen desaparece.
- La interfaz web no muestra el resumen `answer` de la investigación.
- Las variantes usan sufijos en inglés aunque la pregunta esté en español.

## Límites de alcance ya declarados

No hay índice propio, historial, autenticación, observabilidad ni pruebas de carga. Ver
[limitaciones](../limitaciones.md) y [plan](../roadmap.md).
