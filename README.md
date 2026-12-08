# dnd-dossiers
Dossiers de D&D (Homebrewery) y su versión web.

- `dossiers/*.txt`: fuente única de cada dossier (narxira, eclipso, nabi, dieter, ront).
- `img/`: ilustraciones (`.webp` con fade, listas para usar; `.jpg` originales).
- `tools/feather.py`: pasa un `.jpg` a `.webp` con borde difuminado al ancho de página.
- `mesa/`: **Tomo** (antes Fogón y Mesa; app de la familia Růnica), PWA liviana para llevar a la mesa (vida, AC, recursos, condiciones, descansos y dossiers sin conexión). Lee los `.txt` de `dossiers/` directo, así que no hay que regenerar nada.
- `tools/build-catalog.py`: genera `mesa/catalog.json` (objetos mágicos y equipo del SRD 5.1, CC BY 4.0, de 5e-bits/5e-database, más íconos de game-icons.net, CC BY 3.0).
- `tools/mesa_assets.py`: genera las miniaturas (`mesa/img/`) y los íconos (`mesa/icons/`).
- `tools/build_web.py`: genera `web/<nombre>-dossier.html` desde los `.txt`. Se publica junto a las hojas de combate.

## Actualizar un dossier
1. Cambiar el `.txt` (o las imágenes).
2. `python3 tools/build_web.py` → regenera las páginas web.
3. Republicar la web de hojas de combate con los archivos de `web/`.
