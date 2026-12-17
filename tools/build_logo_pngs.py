#!/usr/bin/env python3
"""Export the three VALOR logo SVGs to PNG in the approved colourways (BRAND.md s2).

Local only, no network, no paid calls. Renders with headless Chrome so the
Cormorant Garamond / IBM Plex Mono text in the lockups is drawn with the real fonts.
Transparent versions keep an alpha channel; 'on-cream' / 'on-ink' versions are flattened.

Usage: python3 tools/build_logo_pngs.py   (run from the repo root)
"""
import os, re, subprocess, tempfile
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "assets")
OUT = os.path.join(ROOT, "press-kit", "01-logo-png")

INK, CREAM, GOLD = "#1c1917", "#fbf7ee", "#b08d3c"
# (file stem, svg, viewBox w, h)
LOGOS = [
    ("mark", "valor-mark.svg", 120, 120),
    ("logo-primary", "valor-logo-primary.svg", 560, 160),
    ("logo-stacked", "valor-logo-stacked.svg", 360, 340),
]
# colourway name -> (stroke/fill colour, background or None for transparent)
WAYS = {
    "ink": (INK, None),
    "cream": (CREAM, None),
    "gold": (GOLD, None),
    "ink-on-cream": (INK, CREAM),
    "cream-on-ink": (CREAM, INK),
    "gold-on-ink": (GOLD, INK),
}
WIDTHS = {  # output widths in px; height follows the aspect ratio
    "mark": [64, 512, 1024],
    "logo-primary": [560, 1120, 2240],
    "logo-stacked": [360, 720, 1440],
}

def render(svg_text, w, h, out):
    with tempfile.TemporaryDirectory() as td:
        html = os.path.join(td, "r.html")
        with open(html, "w") as f:
            f.write(f'<html><body style="margin:0;background:transparent">'
                    f'<div style="width:{w}px;height:{h}px">{svg_text}</div></body></html>')
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
                        "--hide-scrollbars", "--default-background-color=00000000",
                        f"--window-size={w},{h}", f"--screenshot={out}", "file://" + html],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def main():
    os.makedirs(OUT, exist_ok=True)
    n = 0
    for stem, svg, vw, vh in LOGOS:
        raw = open(os.path.join(SRC, svg)).read()
        for way, (colour, bg) in WAYS.items():
            recoloured = raw.replace('color="#1c1917"', f'color="{colour}"')
            if stem == "mark":  # mark has no color attr; it strokes with the default black
                recoloured = recoloured.replace("<svg ", f'<svg color="{colour}" ', 1).replace('stroke="currentColor"', 'stroke="currentColor"')
                recoloured = recoloured.replace('stroke="currentColor"', f'stroke="{colour}"').replace('fill="currentColor"', f'fill="{colour}"')
            recoloured = re.sub(r'<svg ', f'<svg width="100%" height="100%" ', recoloured, count=1)
            for w in WIDTHS[stem]:
                h = round(w * vh / vw)
                name = f"{stem}-{way}-{w}w.png"
                path = os.path.join(OUT, name)
                render(recoloured, w, h, path)
                im = Image.open(path).convert("RGBA")
                if bg:
                    base = Image.new("RGBA", im.size, bg)
                    base.alpha_composite(im)
                    im = base.convert("RGB")
                im.save(path, optimize=True)
                n += 1
    print(f"wrote {n} PNGs to {os.path.relpath(OUT, ROOT)}")

if __name__ == "__main__":
    main()
