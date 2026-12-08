# 03. Arquitectura

Es un monolito pequeño: un solo paquete de Python, sin base de datos externa, sin colas ni
procesos en segundo plano.

## Contexto

```mermaid
flowchart TB
    U[Persona o agente] --> UWR[Universal Web Research]
    UWR --> P[Buscadores externos]
    UWR --> W[Paginas web publicas]
    UWR --> C[(Cache SQLite local)]
```

El diagrama muestra las cuatro fronteras: quien pregunta, los buscadores, las páginas y el archivo
de caché. No muestra que SearXNG, cuando se usa, lo opera el propio usuario.

## Componentes

```mermaid
flowchart LR
    CLI[cli.py] --> BE[build_engine]
    API[api/app.py] --> BE
    API --> HLP[help.py]
    BE --> ENG[ResearchEngine]
    ENG --> PLN[QueryPlanner]
    ENG --> AGG[SearchAggregator]
    ENG --> FET[SafeFetcher]
    ENG --> EXT[UniversalExtractor]
    ENG --> RNK[Ranker]
    ENG --> VER[EvidenceVerifier]
    ENG --> SYN[ExtractiveSynthesizer]
    AGG --> PRV[Proveedores]
    AGG --> CACHE[(SQLiteCache)]
    FET --> SAF[validate_public_http_url]
    FET --> ROB[RobotsPolicy]
```

La caché pertenece al agregador, no al motor. El chat de ayuda no pasa por el motor ni usa la red.
El diagrama omite los modelos de `models.py`, que atraviesan todas las piezas.

## Investigación paso a paso

```mermaid
sequenceDiagram
    participant C as Cliente
    participant E as ResearchEngine
    participant A as SearchAggregator
    participant F as SafeFetcher
    C->>E: research(request)
    loop como maximo 2 rondas efectivas
        loop cada consulta planificada
            E->>A: search(consulta)
            A-->>E: resultados y avisos
            E->>F: descargar nuevos, 6 a la vez
            F-->>E: documentos o errores
        end
        E->>E: ordenar y medir cobertura
    end
    E-->>C: respuesta, fuentes y avisos
```

Las consultas de una ronda se ejecutan una tras otra; solo las descargas de cada consulta son
concurrentes (`FETCH_CONCURRENCY = 6`). El tope de dos rondas no está escrito como tal: surge del
planificador (ver [explicación del código](06-deep-code-explanation.md#planificador-y-rondas)).

## Decisiones de arquitectura

| Decisión | Registro | Consecuencia práctica |
|---|---|---|
| Independencia de proveedor | [ADR-0001](../adr/0001-provider-agnostic.md) | Un buscador nuevo es un archivo y su registro en `providers/factory.py` |
| Evidencia primero | [ADR-0002](../adr/0002-evidence-first.md) | La fuente viaja desde el proveedor hasta la respuesta |
| Descarga segura | [ADR-0003](../adr/0003-safe-fetching.md) | Redirecciones manuales y validación de destino |
| Motor nuevo en cada solicitud (`build_engine`) | `NO DOCUMENTADO EN EL REPOSITORIO` | Sin estado compartido; la caché de `robots.txt` no sobrevive entre solicitudes |

## Concurrencia

La API y la terminal usan `asyncio`. Tres operaciones son síncronas dentro de ese bucle: la
resolución de nombres (`socket.getaddrinfo`), SQLite y la extracción de HTML o PDF. Mientras una
corre, el servidor no atiende otra cosa. `INFERENCIA`: con un solo usuario no se nota; con un PDF
grande o varios usuarios, sí.
