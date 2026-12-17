#!/usr/bin/env python3
"""
VALOR merchandise & packaging assets, as flat vector mockups.
Reads the outlined wordmark from logo-wordmark.svg and composes
labels, tags, stickers and packaging SVGs. Units are millimetres.

    python3 generate_merch.py
"""
import os
import re

HERE = os.path.abspath(os.path.dirname(__file__))
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "03-assets"))

BONE = "#F6F2EA"
NOIR = "#141416"
GILT = "#CE9F6E"
ESPRESSO = "#4F3E32"
STONE = "#8C867E"
SAND = "#D6C8B5"

MONO = "'IBM Plex Mono','SF Mono',Menlo,monospace"
SERIF = "'Didot','Bodoni 72',Georgia,serif"


def wordmark_geometry():
    """Return (path_d, width, height) from the generated wordmark SVG."""
    src = open(os.path.join(HERE, "..", "..", "02-identity", "logo-wordmark.svg")).read()
    d = re.search(r'<path fill="[^"]*" d="([^"]+)"', src).group(1)
    vb = re.search(r'viewBox="([^"]+)"', src).group(1).split()
    return d, float(vb[2]), float(vb[3])


WM_D, WM_W, WM_H = wordmark_geometry()


def wm(width, x, y, fill):
    """Place the wordmark at width `width` with top-left at (x, y)."""
    s = width / WM_W
    return (f'<g transform="translate({x:.3f} {y:.3f}) scale({s:.5f})">'
            f'<path fill="{fill}" d="{WM_D}"/></g>')


def cross(x, y, h, fill):
    """The sword-cross mark, height h, top-left at (x, y)."""
    s = h / 140.0
    return (f'<g transform="translate({x:.3f} {y:.3f}) scale({s:.5f})" fill="{fill}">'
            '<path d="M50 2l5 7-5 7-5-7z"/>'
            '<path d="M46 16h8v21h-8z"/>'
            '<path d="M16 37h68v7H16z"/>'
            '<path d="M46 44h8v68l-4 21-4-21z"/></g>')


def svg(w_mm, h_mm, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w_mm}mm" height="{h_mm}mm" '
            f'viewBox="0 0 {w_mm} {h_mm}">\n{body}\n</svg>\n')


def write(name, content):
    open(os.path.join(OUT, name), "w").write(content)


# ---------------------------------------------------------------- hangtag
def hangtag():
    w, h = 63.5, 101.6
    b = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{BONE}"/>',
         f'<rect x="4" y="4" width="{w-8}" height="{h-8}" fill="none" stroke="{NOIR}" stroke-width="0.4"/>',
         f'<circle cx="{w/2:.1f}" cy="9" r="2.2" fill="{BONE}" stroke="{NOIR}" stroke-width="0.4"/>',
         cross(w/2 - 7, 16, 18, GILT),
         wm(38, (w - 38) / 2, 42, NOIR),
         f'<line x1="12" y1="62" x2="{w-12}" y2="62" stroke="{NOIR}" stroke-width="0.3"/>',
         f'<text x="{w/2:.1f}" y="70" text-anchor="middle" font-family="{MONO}" font-size="2.6" letter-spacing="0.5" fill="{NOIR}">CHAPTER I · THE WHOLE ARMOR</text>',
         f'<text x="{w/2:.1f}" y="75" text-anchor="middle" font-family="{MONO}" font-size="2.2" letter-spacing="0.4" fill="{STONE}">EPHESIANS 6:10-18</text>',
         f'<text x="{w/2:.1f}" y="88" text-anchor="middle" font-family="{MONO}" font-size="2.0" letter-spacing="0.5" fill="{STONE}">SOLI DEO GLORIA</text>',
         f'<text x="{w/2:.1f}" y="94" text-anchor="middle" font-family="{MONO}" font-size="1.9" letter-spacing="0.4" fill="{STONE}">VALOR · EST. MMXXVI</text>']
    write("hangtag.svg", svg(w, h, "\n".join(b)))


# ------------------------------------------------------------ woven label
def woven_label():
    w, h = 60, 25
    b = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{NOIR}"/>',
         f'<rect x="1" y="1" width="{w-2}" height="{h-2}" fill="none" stroke="{BONE}" stroke-width="0.25" stroke-dasharray="0.8 0.8"/>',
         cross(6, 6, 13, GILT),
         wm(30, 22, 4, BONE),
         f'<text x="22" y="19.5" font-family="{MONO}" font-size="2.4" letter-spacing="0.6" fill="{GILT}">M</text>',
         f'<text x="{w-2.4}" y="{h-2.4}" text-anchor="end" font-family="{MONO}" font-size="1.6" letter-spacing="0.3" fill="{STONE}">S.D.G.</text>']
    write("woven-label.svg", svg(w, h, "\n".join(b)))


# ------------------------------------------------------------- care label
def care_label():
    w, h = 50, 42
    rows = [
        ("VALOR", 4.6, NOIR, 0.8),
        ("CHRISTIAN STREET LUXURY", 2.0, STONE, 0.35),
        ("CHAPTER I · THE WHOLE ARMOR", 2.0, STONE, 0.35),
        ("", 1.4, STONE, 0),
        ("100% COTTON · 520 GSM FRENCH TERRY", 1.9, NOIR, 0.2),
        ("WASH COLD, INSIDE OUT. HANG DRY.", 1.9, NOIR, 0.2),
        ("NO BLEACH. IRON LOW IF NEEDED.", 1.9, NOIR, 0.2),
        ("REPAIRED FOR LIFE AT VALOR.", 1.9, NOIR, 0.2),
        ("", 1.4, STONE, 0),
        ("EPH 6:11 · MADE IN PORTUGAL", 1.8, STONE, 0.25),
        ("S.D.G. · RN 00000000", 1.8, STONE, 0.25),
    ]
    y = 6
    parts = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{BONE}"/>',
             f'<rect x="1" y="1" width="{w-2}" height="{h-2}" fill="none" stroke="{NOIR}" stroke-width="0.2"/>']
    for text, size, fill, track in rows:
        if text:
            parts.append(f'<text x="{w/2:.1f}" y="{y:.1f}" text-anchor="middle" font-family="{MONO if size < 3 else SERIF}" '
                         f'font-size="{size}" letter-spacing="{track}" fill="{fill}">{text}</text>')
        y += size * 2.1 + 1.6
    write("care-label.svg", svg(w, h, "\n".join(parts)))


# ---------------------------------------------------------------- sticker
def sticker():
    s = 76.2
    c = s / 2
    b = [f'<circle cx="{c}" cy="{c}" r="{c}" fill="{NOIR}"/>',
         f'<circle cx="{c}" cy="{c}" r="{c-2.5}" fill="none" stroke="{GILT}" stroke-width="0.4"/>',
         cross(c - 9, c - 30, 26, GILT),
         wm(40, c - 20, c + 0, BONE),
         f'<text x="{c}" y="{c+14}" text-anchor="middle" font-family="{MONO}" font-size="2.6" letter-spacing="0.8" fill="{GILT}">SOLI DEO GLORIA</text>']
    write("sticker.svg", svg(s, s, "\n".join(b)))


# ------------------------------------------------------------ mailer box
def mailer():
    w, h = 300, 200
    b = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{NOIR}"/>',
         f'<rect x="6" y="6" width="{w-12}" height="{h-12}" fill="none" stroke="{GILT}" stroke-width="0.5"/>',
         cross(w / 2 - 14, 40, 36, GILT),
         wm(120, w / 2 - 60, 92, BONE),
         f'<text x="{w/2}" y="150" text-anchor="middle" font-family="{MONO}" font-size="4.4" letter-spacing="1.2" fill="{STONE}">CHRISTIAN STREET LUXURY</text>',
         f'<text x="{w/2}" y="166" text-anchor="middle" font-family="{MONO}" font-size="4.0" letter-spacing="0.8" fill="{GILT}">DRESS COURAGE · S.D.G.</text>']
    write("mailer-box.svg", svg(w, h, "\n".join(b)))


# -------------------------------------------------------------- dust bag
def dust_bag():
    w, h = 200, 280
    b = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{BONE}"/>',
         f'<rect x="0" y="0" width="{w}" height="{h}" fill="none" stroke="{SAND}" stroke-width="1.2"/>',
         f'<line x1="0" y1="26" x2="{w}" y2="26" stroke="{SAND}" stroke-width="0.6" stroke-dasharray="3 2"/>',
         f'<path d="M10 26 Q{w/2} 66 {w-10} 26" fill="none" stroke="{ESPRESSO}" stroke-width="1.4"/>',
         cross(w / 2 - 8, 108, 22, GILT),
         wm(92, (w - 92) / 2, 150, ESPRESSO),
         f'<text x="{w/2}" y="176" text-anchor="middle" font-family="{MONO}" font-size="3.4" letter-spacing="1" fill="{STONE}">SOLI DEO GLORIA</text>']
    write("dust-bag.svg", svg(w, h, "\n".join(b)))


# ------------------------------------------------------- scripture paper
def scripture_paper():
    w, h = 210, 297  # A4
    refs = ["EPH 6:11", "PSA 23:4", "JOS 1:9", "ROM 8:28", "ISA 41:10",
            "MAT 11:28", "PHP 4:13", "PRO 3:5", "JER 29:11", "HEB 11:1",
            "PSA 27:1", "ROM 12:2", "GAL 2:20", "1CO 13:4", "PSA 119:105",
            "JHN 1:5", "2TI 1:7", "MIC 6:8", "PSA 46:10", "REV 22:13"]
    rows = []
    y = 12
    i = 0
    while y < h - 8:
        x = 10 + (i % 5) * 3.2
        for j in range(4):
            ref = refs[(i + j) % len(refs)]
            rows.append(f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="3.2" letter-spacing="0.8" fill="{SAND}">{ref}</text>')
            x += 48
        y += 9
        i += 2
    body = f'<rect x="0" y="0" width="{w}" height="{h}" fill="{BONE}"/>\n' + "\n".join(rows)
    write("scripture-paper.svg", svg(w, h, body))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    hangtag(); woven_label(); care_label(); sticker(); mailer(); dust_bag(); scripture_paper()
    print("wrote merch assets to", OUT)
