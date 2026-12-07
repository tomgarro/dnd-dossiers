#!/usr/bin/env python3
"""Genera los recursos livianos de la PWA Mesa: miniaturas de personajes e íconos.
Uso: python3 tools/mesa_assets.py
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "mesa"

# Miniaturas (16:10) desde el arte de la página 2, con el foco en el personaje
FOCO = {"dieter": (.50, .42), "eclipso": (.47, .45), "nabi": (.36, .45), "narxira": (.50, .45), "ront": (.55, .42)}

def miniaturas():
    (OUT / "img").mkdir(parents=True, exist_ok=True)
    for slug, (fx, fy) in FOCO.items():
        im = Image.open(ROOT / "img" / f"{slug}-p2.webp").convert("RGBA")
        bg = Image.new("RGBA", im.size, (20, 16, 12, 255)); bg.alpha_composite(im); im = bg.convert("RGB")
        w, h = im.size
        m = int(w * .07)                       # saca el borde difuminado
        im = im.crop((m, int(h * .06), w - m, h - int(h * .04))); w, h = im.size
        cw = min(w, int(h * 1.6)); ch = int(cw / 1.6)
        x = min(max(int(fx * w - cw / 2), 0), w - cw); y = min(max(int(fy * h - ch / 2), 0), h - ch)
        im = im.crop((x, y, x + cw, y + ch)).resize((720, 450), Image.LANCZOS)
        im.save(OUT / "img" / f"{slug}.webp", "WEBP", quality=72, method=6)

def d20(size, pad, fondo, redondeo):
    """Ícono: d20 dorado sobre cuero rojo oscuro. pad = margen transparente (para launchers viejos)."""
    S = 1024
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    p = int(S * pad)
    if fondo:
        r = int(S * redondeo)
        # degradado radial simple: centro más cálido
        base = Image.new("RGBA", (S, S), (40, 14, 10, 255))
        for i in range(60, 0, -1):
            t = i / 60
            c = (int(40 + 80 * (1 - t)), int(14 + 22 * (1 - t)), int(10 + 10 * (1 - t)), 255)
            e = int((S / 2) * t * 1.45)
            ImageDraw.Draw(base).ellipse((S / 2 - e, S * .44 - e, S / 2 + e, S * .44 + e), fill=c)
        mask = Image.new("L", (S, S), 0)
        ImageDraw.Draw(mask).rounded_rectangle((p, p, S - p, S - p), r, fill=255)
        im.paste(base, (0, 0), mask)
        if r:   # filete dorado solo en el ícono redondeado (el maskable se recorta)
            ImageDraw.Draw(im).rounded_rectangle((p + 10, p + 10, S - p - 10, S - p - 10), r - 8, outline=(196, 164, 85, 255), width=10)
    # hexágono del d20
    cx, cy = S / 2, S / 2 + S * .01
    R = (S / 2 - p) * (.68 if fondo else .9)
    hexa = [(cx + R * math.sin(math.radians(a)), cy - R * math.cos(math.radians(a))) for a in range(0, 360, 60)]
    gold, deep, light = (214, 176, 92, 255), (150, 112, 46, 255), (246, 222, 150, 255)
    dr = ImageDraw.Draw(im)
    dr.polygon(hexa, fill=deep)
    top, ur, lr, bot, ll, ul = hexa
    ri = R * .52
    tri = [(cx, cy - ri), (cx + ri * .866, cy + ri * .5), (cx - ri * .866, cy + ri * .5)]
    # caras: claras arriba, oscuras abajo
    dr.polygon([top, ur, tri[0]], fill=light); dr.polygon([top, ul, tri[0]], fill=(236, 206, 128, 255))
    dr.polygon([ur, lr, tri[1]], fill=gold); dr.polygon([ul, ll, tri[2]], fill=(196, 158, 76, 255))
    dr.polygon([lr, bot, tri[1]], fill=deep); dr.polygon([ll, bot, tri[2]], fill=(132, 96, 38, 255))
    dr.polygon([tri[0], ur, tri[1]], fill=gold); dr.polygon([tri[0], ul, tri[2]], fill=(205, 168, 84, 255))
    dr.polygon([tri[1], bot, tri[2]], fill=(170, 130, 56, 255))
    dr.polygon(tri, fill=(230, 196, 112, 255))
    line = (88, 24, 13, 255); w = max(6, int(R * .03))
    for a, b in [(top, tri[0]), (ur, tri[0]), (ul, tri[0]), (ur, tri[1]), (lr, tri[1]), (bot, tri[1]), (bot, tri[2]), (ll, tri[2]), (ul, tri[2])]:
        dr.line([a, b], fill=line, width=w)
    dr.line(tri + [tri[0]], fill=line, width=w); dr.line(hexa + [hexa[0]], fill=line, width=w + 2, joint="curve")
    # "20" en la cara central
    from PIL import ImageFont
    try:
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", int(ri * .62))
    except OSError:
        f = ImageFont.load_default()
    dr.text((cx, cy + ri * .1), "20", font=f, fill=(88, 24, 13, 255), anchor="mm")
    return im.resize((size, size), Image.LANCZOS)

def iconos():
    d = OUT / "icons"; d.mkdir(parents=True, exist_ok=True)
    for s in (48, 72, 96, 144, 192, 512):
        d20(s, .04, True, .22).save(d / f"icon-{s}.png", optimize=True)
    d20(512, 0, True, 0).save(d / "maskable-512.png", optimize=True)          # sangrado completo
    ap = d20(180, 0, True, 0).convert("RGB"); ap.save(d / "apple-touch-icon.png", optimize=True)
    d20(64, .02, True, .22).save(d / "favicon-64.png", optimize=True)

if __name__ == "__main__":
    miniaturas(); iconos(); print("listo")
