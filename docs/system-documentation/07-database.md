# 07. Persistencia

No hay base de datos de aplicación, migraciones ni historial. Lo que la aplicación guarda es una
**caché de respuestas de buscadores** en un archivo SQLite (`storage/cache.py`).

## Ubicación

| Entorno | Ruta | Duración del archivo |
|---|---|---|
| Local | `~/.cache/universal-web-research/cache.sqlite3` | Hasta que se borre a mano |
| Docker Compose | `/tmp/uwr-cache.sqlite3` dentro del contenedor | Se pierde al recrear el contenedor |

Se cambia con `CACHE_PATH`.

## Esquema

```mermaid
erDiagram
    cache {
        TEXT key PK
        TEXT value
        TEXT created_at
    }
```

Es una sola tabla sin relaciones. Se crea al construir `SQLiteCache` con `CREATE TABLE IF NOT
EXISTS`; no hay versión de esquema.

## Diccionario

| Columna | Contenido |
|---|---|
| `key` | `proveedor:max_results:texto de la consulta`, en texto claro |
| `value` | JSON `{"results": [...]}` con los `SearchResult` |
| `created_at` | Fecha UTC de `CURRENT_TIMESTAMP` |

## Quién la usa

| Operación | Código | Cuándo |
|---|---|---|
| Crear | `SQLiteCache.__init__` | En cada `build_engine`, es decir, en cada solicitud |
| Leer | `get`, desde `SearchAggregator._cached` | Antes de consultar un proveedor |
| Escribir | `set`, desde el mismo método | Si el proveedor devolvió al menos un resultado |
| Borrar | No existe | |

## Comportamientos no evidentes

- Las entradas vencidas (`CACHE_TTL_SECONDS`, 3600) se ignoran pero **no se eliminan**: el archivo
  crece y conserva el texto de las consultas.
- Respuestas vacías y errores no se guardan.
- La clave no incluye la dirección ni la credencial del proveedor: al cambiar `SEARXNG_URL` se
  siguen sirviendo resultados anteriores hasta que venzan.
- Un `INSERT OR REPLACE` renueva `created_at`.
- No se guarda el texto de las páginas, ni los informes, ni las preguntas del chat de ayuda.

Para borrar: eliminar el archivo con la aplicación detenida. El diseño de un historial está
descrito como pendiente en [puesta en marcha](../despliegue.md); no está implementado.
