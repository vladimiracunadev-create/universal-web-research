# Publicar una versión

1. CI en verde en `main`.
2. Actualizar la versión en `pyproject.toml` y `src/universal_web_research/__init__.py`.
3. `uv lock` y confirmar `uv.lock`.
4. Mover «Unreleased» del CHANGELOG a la versión nueva, con fecha.
5. Revisar README, portada y capturas: que no afirmen algo que ya cambió.
6. Probar a mano Buscar, Investigar y Ayuda.
7. Etiquetar y publicar: `gh release create vX.Y.Z --generate-notes`.
8. Mientras sea alfa, marcar como *prerelease*.
