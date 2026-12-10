"""Sube la versión de Vellum en todos los lugares a la vez: python3 tools/version.py 1.18.0
(index.html: VER y meta app-version · sw.js: caché · app.json). Después: una línea en CHANGELOG.md y un commit."""
import json
import pathlib
import re
import sys

v = sys.argv[1]
assert re.fullmatch(r"\d+\.\d+\.\d+", v), "versión tipo 1.18.0"
m = pathlib.Path(__file__).resolve().parent.parent / "mesa"
h = (m / "index.html").read_text(encoding="utf-8")
h = re.sub(r'const VER = "[^"]+";', 'const VER = "%s";' % v, h)
h = re.sub(r'<meta name="app-version" content="[^"]+">', '<meta name="app-version" content="%s">' % v, h)
(m / "index.html").write_text(h, encoding="utf-8")
s = (m / "sw.js").read_text(encoding="utf-8")
(m / "sw.js").write_text(re.sub(r'const V = "mesa-[^"]+";', 'const V = "mesa-%s";' % v, s), encoding="utf-8")
a = json.loads((m / "app.json").read_text(encoding="utf-8"))
a["version"] = v
(m / "app.json").write_text(json.dumps(a, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("Vellum", v)
