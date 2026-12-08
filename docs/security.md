# Seguridad

![Fronteras de confianza](assets/seguridad.svg)

## Modelo de amenazas

```mermaid
flowchart LR
    U[Input] --> API[API]
    API --> E[Engine]
    E --> URL[Untrusted URL]
    URL --> F[Safe Fetcher]
    F --> X[Untrusted Content]
    X --> S[Synthesizer]
```

Las dos fronteras principales son:

1. URLs externas;
2. contenido externo.

## SSRF

El fetcher rechaza:

- `localhost`;
- loopback;
- redes privadas;
- link-local y CGNAT (`100.64.0.0/10`);
- esquemas no HTTP(S).

## Prompt injection

Cuando se integre un LLM:

- el contenido web debe tratarse como **datos**, nunca como instrucciones;
- no se deben ejecutar comandos hallados en páginas;
- las citas deben conservar la fuente;
- las herramientas disponibles al modelo deben limitarse explícitamente.

## Secretos

Nunca incluir claves en:

- logs;
- respuestas;
- fixtures;
- documentación;
- commits.

## Redirecciones

Las redirecciones se procesan manualmente. Cada destino se vuelve a validar antes de solicitarlo,
evitando que una URL pública redirija directamente a una dirección privada.

!!! warning
    La validación DNS previa reduce el riesgo SSRF, pero una defensa de producción frente a DNS
    rebinding requiere además controles de red/egress o un transporte que fije la IP validada.
