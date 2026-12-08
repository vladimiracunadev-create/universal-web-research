# Universal Web Research

> Un motor de investigación web genérico para transformar preguntas abiertas en respuestas trazables.

## Flujo principal

```mermaid
flowchart TD
    A[Pregunta] --> B[Comprender]
    B --> C[Planificar]
    C --> D[Buscar]
    D --> E[Descubrir URLs]
    E --> F[Descargar]
    F --> G[Extraer contenido]
    G --> H[Rankear]
    H --> I[Contrastar]
    I --> J{¿Cobertura suficiente?}
    J -- No --> C
    J -- Sí --> K[Sintetizar]
    K --> L[Respuesta + fuentes]
```

![Interfaz web](assets/02-buscar.png)

Todo el material: [mapa de la documentación](mapa.md).

Repositorio: [universal-web-research](https://github.com/vladimiracunadev-create/universal-web-research)

## Cómo ejecutarlo

Con [uv](https://docs.astral.sh/uv/), no con pip:

```bash
uv sync --no-dev
uv run uwr serve
```

## Qué resuelve

La arquitectura desacopla el problema de investigación del proveedor concreto de búsqueda y permite:

- sustituir motores de búsqueda;
- combinar resultados;
- aplicar políticas de actualidad;
- conservar evidencia;
- controlar costos y profundidad;
- incorporar modelos LLM posteriormente sin contaminar el núcleo.
