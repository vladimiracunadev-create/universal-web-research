# 11. Seguridad

Revisión de código y comprobaciones locales con datos simulados. No es una prueba de intrusión y
no se atacó ningún sistema.

## Fronteras de confianza

```mermaid
flowchart TB
    CL[Cliente local] --> API[API sin autenticacion]
    API --> EN[Motor]
    EN --> EXT1[Respuestas de buscadores no confiables]
    EN --> EXT2[Paginas no confiables]
    EXT2 --> PA[Analizadores HTML y PDF]
    EXT1 --> UI[Interfaz web y agentes]
    PA --> UI
```

Todo lo que viene de buscadores y páginas es no confiable. El diagrama no representa la red entre
contenedores.

## Controles presentes

| Control | Evidencia |
|---|---|
| Solo `http` y `https` | `fetch/safety.py` |
| Bloqueo de `localhost` y direcciones no globales, multicast o reservadas, en IPv4 e IPv6 | `fetch/safety.py`, comprobado con varias formas de dirección |
| Revalidación en cada redirección, máximo 5 | `fetch/fetcher.py` |
| Límite de tamaño y de espera | `fetch/fetcher.py` |
| Salida HTML con `textContent` y política CSP en la página | `web/index.html` |
| Enlaces con `noopener noreferrer` y URL validada como HTTP(S) | `web/index.html`, `models.py` |
| Consultas SQL parametrizadas | `storage/cache.py` |
| Avisos sin claves | `core/aggregate.py` |
| Escucha local por defecto; puertos de Compose en `127.0.0.1` | `cli.py`, `docker-compose.yml` |
| Contenedor de la aplicación sin privilegios de root | `Dockerfile` |
| CodeQL, Dependabot, acciones fijadas por SHA, permisos declarados | `.github/` |

## Controles ausentes o parciales

| Ausencia | Consecuencia |
|---|---|
| Autenticación y límite de frecuencia | Quien alcance el puerto puede generar tráfico saliente |
| Validación de la cabecera `Host` | La escucha local no basta como única barrera frente a peticiones originadas en el navegador |
| Fijación de la IP validada | La resolución se repite al conectar: riesgo de *DNS rebinding*, ya declarado en `SECURITY.md` |
| Presupuesto total por solicitud | Ver [riesgos](15-risks-and-technical-debt.md) |
| Aislamiento de los analizadores de PDF y HTML | Un documento costoso ocupa el proceso entero |
| Filtro por tipo de contenido | Se procesa cualquier tipo |
| Cabeceras de seguridad del servidor | La CSP existe solo como etiqueta en la página principal |
| Cifrado y borrado de la caché | Las consultas quedan en texto claro |

## Secretos

Las claves llegan por entorno o `.env`, que está en `.gitignore` y `.dockerignore`. En los archivos
versionados leídos no se vio ninguna clave real; `public` es la clave compartida de Marginalia y
el valor por defecto de `SEARXNG_SECRET` es un marcador local que debe cambiarse en un servidor.
No se revisó el historial de git con una herramienta de secretos.

## Instrucciones escondidas en páginas

El producto no usa un modelo de lenguaje, pero su salida la consume Claude mediante la skill y el
agente del repositorio. Ambos piden tratar el contenido como datos. Es una mitigación por
instrucciones, no una garantía.

## Reporte de vulnerabilidades

El canal privado está en `SECURITY.md`.
