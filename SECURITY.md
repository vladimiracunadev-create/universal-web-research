# Security Policy

## Objetivo

El proyecto procesa URLs y contenido externo no confiable. Por ello, la seguridad no se trata como una función opcional.

## Riesgos principales

- SSRF.
- descargas excesivas;
- redirecciones inesperadas;
- contenido malicioso;
- documentos comprimidos o bombas de memoria;
- prompt injection en contenido web cuando se conecte un LLM;
- exposición accidental de claves API;
- crawling abusivo;
- resultados manipulados por SEO/spam.

## Controles incluidos

- timeout configurable;
- límite máximo de bytes;
- esquemas HTTP/HTTPS solamente;
- bloqueo de hosts localhost y redes privadas;
- user-agent explícito;
- respeto básico de `robots.txt` (si no se puede leer, por redirección o error, se permite la descarga);
- claves sólo por variables de entorno;
- no persistencia de secretos;
- separación entre evidencia y síntesis.

## Reporte

No publiques secretos ni detalles explotables en issues públicos. Usa el
[reporte privado de vulnerabilidades](https://github.com/vladimiracunadev-create/universal-web-research/security/advisories/new).

## Limitaciones conocidas

- La validación DNS ocurre antes de conectar: no protege por completo contra *DNS rebinding*.
- La API no tiene autenticación ni límite de frecuencia: no la expongas a una red.
