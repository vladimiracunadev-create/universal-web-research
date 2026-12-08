# Solución de problemas

| Síntoma | Causa probable | Solución |
|---|---|---|
| `uv` no se reconoce | No instalado o terminal sin reabrir | `winget install --id astral-sh.uv -e` y abrir otra terminal |
| La página no abre en `127.0.0.1:8000` | El servidor está apagado | `uv run uwr serve` o levantar Docker |
| Puerto ocupado | Otro proceso o contenedores activos | `uv run uwr serve --port 8080` |
| Sin resultados | Consulta larga o índice sin cobertura | Menos palabras, probar en inglés |
| `HTTP 429` | Límite del buscador | Esperar o usar clave propia |
| No aparece `searxng` | Falta `SEARXNG_URL` | Ver [puesta en marcha](despliegue.md) |
| `Fetch failed (PermissionError)` | `robots.txt` no lo permite | Abrir el enlace en el navegador |
| `Blocked destination address` | La URL apunta a una red privada | Es la protección esperada |
| Aviso `urllib3 ... SOCKS` en consola | Dependencia opcional ausente | No afecta el funcionamiento |
