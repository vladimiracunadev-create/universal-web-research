# 08. Flujo de datos

## Investigación

```mermaid
flowchart TB
    Q[Consulta] --> V[Validacion Pydantic]
    V --> PL[Planificador]
    PL --> CA{En cache vigente}
    CA -- si --> M[Fusion y deduplicacion]
    CA -- no --> PR[Proveedor externo]
    PR --> M
    PR -. error .-> W[warnings]
    M --> FE[Descarga validada]
    FE --> EX[Extraccion de texto]
    FE -. error .-> SN[Resumen del buscador]
    FE -. error .-> W
    EX --> RK[Ranking]
    SN --> RK
    RK --> SY[Sintesis extractiva]
    SY --> R[Respuesta]
    W --> R
```

La búsqueda simple sigue el mismo camino hasta la fusión y pasa directo al ranking usando los
resúmenes. El diagrama no muestra las rondas ni la caché de `robots.txt`.

## Qué dato sale del equipo

| Destino | Qué recibe |
|---|---|
| Proveedores activos | El texto de la consulta (y sus variantes, si admiten) e IP |
| Sitios de los resultados | IP y `User-Agent`, solo al investigar |
| SearXNG propio | La consulta, que reenvía a sus motores |
| Chat de ayuda | Nada sale |
| `/docs` y `/redoc` | El navegador carga recursos de un CDN externo (comportamiento por defecto de FastAPI) |

## Qué queda en el equipo

La [caché](07-database.md) y los registros de acceso que uvicorn escribe en la consola (en Docker,
en los registros del contenedor). El código propio no emite registros: no importa `logging`.

## Transformaciones

| Etapa | Entrada | Salida |
|---|---|---|
| Adaptador | JSON propio de cada buscador | `SearchResult` |
| Descarga | URL | `FetchedDocument` (bytes) |
| Extracción | Bytes | `ExtractedDocument` (texto) |
| Vista | Documento | `SourceView`: resumen de 240 caracteres |
| Síntesis | Cinco mejores documentos | Texto con extractos de 500 caracteres y URL |

El texto completo de las páginas se descarta al responder: la API no lo devuelve.
