# Arquitectura

![Arquitectura](assets/arquitectura.svg)

![Flujo de una consulta](assets/flujo.svg)

## Contexto

El sistema acepta preguntas arbitrarias. No intenta conocer de antemano el dominio de la consulta.

```mermaid
C4Context
    title Universal Web Research - System Context
    Person(user, "User", "Asks arbitrary questions")
    System(uwr, "Universal Web Research", "Plans and executes web research")
    System_Ext(search, "Search Providers", "Discover web results")
    System_Ext(web, "Open Web", "Documents and pages")
    Rel(user, uwr, "asks")
    Rel(uwr, search, "searches")
    Rel(uwr, web, "fetches")
```

## Contenedores lógicos

```mermaid
flowchart LR
    API[API / CLI] --> ENG[Research Engine]
    ENG --> PLN[Planner]
    ENG --> AGG[Search Aggregator]
    AGG --> PRV[Providers]
    ENG --> FET[Safe Fetcher]
    FET --> EXT[Extractors]
    ENG --> RNK[Ranker]
    ENG --> VER[Verifier]
    ENG --> SYN[Synthesizer]
    ENG --> STO[Cache]
```

## Contratos

### SearchProvider

Todo proveedor implementa:

```python
async def search(query: SearchQuery) -> list[SearchResult]
```

El motor no conoce detalles del proveedor.

### Extractor

Entrada:

- `FetchedDocument`

Salida:

- `ExtractedDocument`

### ResearchEngine

Responsable de:

1. planificar queries;
2. ejecutar proveedores;
3. agregar;
4. descargar;
5. extraer;
6. rankear;
7. decidir si necesita otra iteración;
8. sintetizar.

## Decisiones

Ver [ADRs](adr/README.md).
