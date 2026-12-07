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

def d20(size, pad, redondeo, aro=True):  # ícono viejo (hasta v1.3), queda de referencia
    """Ícono: d20 de líneas doradas sobre negro, con un aro de luz dorada (estética oscura y elegante).
    Se dibuja a 2048 y se achica, para que quede nítido en cualquier tamaño."""
    S = 2048
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    p = int(S * pad); r = int(S * redondeo)
    # fondo negro cálido con un leve resplandor arriba
    fondo = Image.new("RGBA", (S, S), (10, 9, 8, 255))
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((S * .18, S * .14, S * .82, S * .78), fill=(201, 164, 92, 60))
    glow = glow.filter(ImageFilter.GaussianBlur(S * .09))
    fondo.alpha_composite(glow)
    mask = Image.new("L", (S, S), 0)
    if r: ImageDraw.Draw(mask).rounded_rectangle((p, p, S - p, S - p), r, fill=255)
    else: ImageDraw.Draw(mask).rectangle((0, 0, S, S), fill=255)
    im.paste(fondo, (0, 0), mask)
    dr = ImageDraw.Draw(im)
    oro, oro2, oro3 = (201, 164, 92, 255), (236, 205, 140, 255), (150, 118, 60, 255)
    cx, cy = S / 2, S / 2 + S * .005
    if aro:   # aro dorado fino con brillo
        R0 = (S / 2 - p) * .8
        aura = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        ImageDraw.Draw(aura).ellipse((cx - R0, cy - R0, cx + R0, cy + R0), outline=(230, 190, 110, 200), width=int(S * .03))
        im.alpha_composite(aura.filter(ImageFilter.GaussianBlur(S * .018)))
        dr.ellipse((cx - R0, cy - R0, cx + R0, cy + R0), outline=oro2, width=int(S * .012))
    R = (S / 2 - p) * .58
    hexa = [(cx + R * math.sin(math.radians(a)), cy - R * math.cos(math.radians(a))) for a in range(0, 360, 60)]
    top, ur, lr, bot, ll, ul = hexa
    ri = R * .5
    tri = [(cx, cy - ri), (cx + ri * .866, cy + ri * .5), (cx - ri * .866, cy + ri * .5)]
    # caras con un relleno muy sutil para dar volumen
    dr.polygon(hexa, fill=(28, 23, 16, 255))
    dr.polygon(tri, fill=(64, 50, 28, 255))
    dr.polygon([top, ur, tri[0]], fill=(44, 36, 22, 255)); dr.polygon([top, ul, tri[0]], fill=(38, 31, 19, 255))
    w = max(2, int(S * .016))
    for a, b in [(top, tri[0]), (ur, tri[0]), (ul, tri[0]), (ur, tri[1]), (lr, tri[1]), (bot, tri[1]), (bot, tri[2]), (ll, tri[2]), (ul, tri[2])]:
        dr.line([a, b], fill=oro3, width=w)
    dr.line(tri + [tri[0]], fill=oro2, width=w)
    dr.line(hexa + [hexa[0]], fill=oro, width=int(w * 1.5), joint="curve")
    return im.resize((size, size), Image.LANCZOS)

def iconos():
    """Desde v1.4 Mesa es de la familia Růnica: aro de runas de Růnica con un d20 en el centro.
    Fuente: tools/mesa_icono.svg (redondeado) y tools/mesa_icono_full.svg (sangrado completo). Se dibujan con Chrome."""
    import asyncio
    from playwright.async_api import async_playwright
    d = OUT / "icons"; d.mkdir(parents=True, exist_ok=True)
    tareas = [("mesa_icono.svg", 512, "icon-512.png", .03), ("mesa_icono.svg", 192, "icon-192.png", .03),
              ("mesa_icono_full.svg", 512, "maskable-512.png", 0), ("mesa_icono_full.svg", 180, "apple-touch-icon.png", 0)]
    async def run():
        async with async_playwright() as p:
            b = await p.chromium.launch(args=["--no-sandbox"])
            for src, n, out, pad in tareas:
                pg = await b.new_page(viewport={"width": n, "height": n})
                svg = (ROOT / "tools" / src).read_text(); m = int(n * pad)
                await pg.set_content('<body style="margin:0;background:transparent">' + svg.replace("<svg ", '<svg preserveAspectRatio="none" style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx" ' % (m, m, n - 2 * m, n - 2 * m), 1))
                await pg.screenshot(path=str(d / out), omit_background=pad > 0); await pg.close()
            await b.close()
    asyncio.run(run())

if __name__ == "__main__":
    miniaturas(); iconos(); print("listo")
