# Contributing

## Flujo recomendado

1. Crear issue.
2. Crear rama `feat/...`, `fix/...` o `docs/...`.
3. Agregar/actualizar tests.
4. Ejecutar:

```bash
uv sync
uv run ruff check .
uv run pytest
uv run mypy src
```

1. Actualizar documentación cuando cambie un contrato público.
2. Abrir Pull Request.

## Convenciones

- Dependencias con **uv, no pip**: `uv add <paquete>` (o `uv add --dev`) y confirmar `uv.lock`.
- Código en inglés.
- Documentación principal puede ser bilingüe, priorizando claridad.
- Funciones pequeñas y testeables.
- Proveedores externos detrás de interfaces.
- Ninguna clave API en el repositorio.
- Una decisión arquitectónica relevante debe registrarse como ADR.

## Definition of Done

- tests verdes;
- lint verde;
- sin secretos;
- docs actualizadas;
- errores manejados;
- contratos tipados;
- trazabilidad preservada.
