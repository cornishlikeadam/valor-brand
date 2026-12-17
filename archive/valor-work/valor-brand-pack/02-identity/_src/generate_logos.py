#!/usr/bin/env python3
"""
VALOR logo system generator.
Extracts real Didot glyph outlines (macOS system font) and composes the
wordmark, lockups and marks as clean SVG paths. Run from this folder:

    python3 generate_logos.py

Output goes to the parent folder (02-identity/).
"""
import os
from fontTools.ttLib import TTCollection
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.misc.transform import Transform

FONT_PATH = "/System/Library/Fonts/Supplemental/Didot.ttc"
FACE_REGULAR = 0
FACE_BOLD = 2
OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

NOIR = "#141416"
GILT = "#CE9F6E"
BONE = "#F6F2EA"


def load_face(face_index):
    coll = TTCollection(FONT_PATH)
    return coll.fonts[face_index]


class Wordmark:
    def __init__(self, text, face_index=FACE_REGULAR, cap_height=220, tracking_em=0.24):
        self.font = load_face(face_index)
        self.glyph_set = self.font.getGlyphSet()
        self.cmap = self.font.getBestCmap()
        self.upm = self.font["head"].unitsPerEm
        self.cap = self.font["OS/2"].sCapHeight or 700
        self.scale = cap_height / self.cap
        self.tracking = tracking_em * self.upm
        self.text = text
        self.advances = self.font["hmtx"]

    def glyph_path(self, ch, x_units):
        gname = self.cmap[ord(ch)]
        pen = SVGPathPen(self.glyph_set)
        t = Transform(self.scale, 0, 0, -self.scale, x_units * self.scale,
                      self.cap * self.scale)
        self.glyph_set[gname].draw(TransformPen(pen, t))
        adv = self.advances[gname][0]
        return pen.getCommands(), adv

    def build(self):
        x = 0
        parts = []
        for ch in self.text:
            d, adv = self.glyph_path(ch, x)
            parts.append(d)
            x += adv + self.tracking
        width = (x - self.tracking) * self.scale
        height = self.cap * self.scale
        return " ".join(parts), width, height


def svg(width, height, body, vb=None):
    vb = vb or f"0 0 {width:g} {height:g}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" '
            f'width="{width:g}" height="{height:g}">\n{body}\n</svg>\n')


def cross_mark(fill, scale=1.0, x=0.0, y=0.0):
    """Sword-cross mark drawn in a 100x140 box, scaled & translated."""
    s = scale
    g = (f'<g transform="translate({x:g} {y:g}) scale({s:g})" fill="{fill}">\n'
         '  <path d="M50 2l5 7-5 7-5-7z"/>\n'                  # pommel diamond
         '  <path d="M46 16h8v21h-8z"/>\n'                      # grip
         '  <path d="M16 37h68v7H16z"/>\n'                      # guard
         '  <path d="M46 44h8v68l-4 21-4-21z"/>\n'              # blade
         '</g>')
    return g


def wordmark_svg(text="VALOR", face=FACE_REGULAR, tracking=0.24, fill=NOIR):
    w = Wordmark(text, face, tracking_em=tracking)
    d, width, height = w.build()
    pad = 8
    body = (f'  <path fill="{fill}" d="{d}"/>')
    return svg(round(width + 2 * pad, 1), round(height + 2 * pad, 1),
               f'<g transform="translate({pad} {pad})">\n{body}\n</g>')


def main():
    os.makedirs(OUT, exist_ok=True)
    write = lambda name, content: open(os.path.join(OUT, name), "w").write(content)

    # 1. Wordmark only
    write("logo-wordmark.svg", wordmark_svg())

    # 2. Wordmark, bone on transparent (for dark grounds)
    write("logo-wordmark-bone.svg", wordmark_svg(fill=BONE))

    # 3. Vertical lockup: cross over wordmark
    w = Wordmark("VALOR", FACE_REGULAR, cap_height=220, tracking_em=0.24)
    d, width, height = w.build()
    pad = 10
    mark_w = 64
    mark_h = mark_w * 1.4
    total_w = width + 2 * pad
    total_h = mark_h + 60 + height + 2 * pad
    body = (f'  {cross_mark(GILT, scale=mark_w/100, x=(total_w-mark_w)/2, y=pad)}\n'
            f'  <g transform="translate({pad} {pad + mark_h + 60})">\n'
            f'    <path fill="{NOIR}" d="{d}"/>\n  </g>')
    write("logo-primary.svg", svg(round(total_w, 1), round(total_h, 1), body))

    # 4. Horizontal lockup: mark left, wordmark right
    mark_w = 74
    mark_h = mark_w * 1.4
    gap = 34
    pad = 8
    total_w = pad + mark_w + gap + width + pad
    total_h = max(mark_h, height) + 2 * pad
    yoff = (total_h - mark_h) / 2
    yword = (total_h - height) / 2
    body = (f'  {cross_mark(GILT, scale=mark_w/100, x=pad, y=yoff)}\n'
            f'  <g transform="translate({pad + mark_w + gap} {yword})">\n'
            f'    <path fill="{NOIR}" d="{d}"/>\n  </g>')
    write("logo-horizontal.svg", svg(round(total_w, 1), round(total_h, 1), body))

    # 5. Cross mark alone
    write("cross-mark.svg", svg(100, 140,
          f'  {cross_mark(GILT)}\n'))

    # 6. Monogram: Didot V inside a thin ring
    v = Wordmark("V", FACE_REGULAR, cap_height=190, tracking_em=0)
    vd, vw, vh = v.build()
    size = 360
    cx = cy = size / 2
    r = 170
    vx = cx - vw / 2
    vy = cy - vh / 2 + 6
    body = (f'  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{NOIR}" stroke-width="3"/>\n'
            f'  <g transform="translate({vx:.1f} {vy:.1f})">\n'
            f'    <path fill="{NOIR}" d="{vd}"/>\n  </g>')
    write("monogram-v.svg", svg(size, size, body))

    # 7. Favicon: noir tile, gilt mark
    body = (f'  <rect width="128" height="128" rx="28" fill="{NOIR}"/>\n'
            f'  {cross_mark(GILT, scale=0.62, x=33, y=19)}\n')
    write("favicon.svg", svg(128, 128, body))

    print("wrote logo set to", OUT)


if __name__ == "__main__":
    main()
