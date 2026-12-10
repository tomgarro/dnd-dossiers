# dnd-dossiers · guía para Claude

Dossiers de D&D y **Vellum** (`mesa/`, antes Tomo/Fogón/Mesa), app de la familia Růnica. Español rioplatense con los términos del PHB 2014 en inglés. Dados nunca en la app: siempre físicos.

Sigue los estándares de `tomgarro/mothership` → `kit/STANDARDS.md`. `mesa/tom-update.js` y `mesa/tom-push-client.js` son copias del kit: se actualizan desde ahí.

## Publicar una versión
1. `python3 tools/version.py X.Y.Z` (index.html, sw.js y app.json quedan iguales).
2. Una línea en `CHANGELOG.md`.
3. Probar: `python3 tools/smoke.py mesa` (celu, iPhone, tablet, PC) y `python3 tools/check_update.py mesa` (se actualiza sola).
4. Un commit a `main` titulado `Vellum vX.Y.Z · qué cambió`. Los equipos se actualizan solos.
