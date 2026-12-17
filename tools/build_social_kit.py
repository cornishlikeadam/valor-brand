#!/usr/bin/env python3
"""Build the VALOR social kit (profile pictures, banners, highlight covers, post templates)
from the repo's own logo SVGs, tokens and catalog plates. Local only, $0.

Outputs PNG + editable HTML sources in press-kit/02-social/.
Templates carry [BRACKETED] placeholders instead of dates, counts or claims.
Usage: python3 tools/build_social_kit.py   (from repo root)
"""
import os, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "press-kit", "02-social")
HTML = os.path.join(OUT, "src")
LOGO = os.path.join(ROOT, "press-kit", "01-logo-png")
PLATES = os.path.join(ROOT, "lookbook", "plates")

CSS = """
:root{--ink:#1c1917;--cream:#fbf7ee;--oxblood:#7d1a25;--gold:#b08d3c;--sage:#5c6656;--plaster:#e7dfd2;--line:#d8cfc0;
--display:"Cormorant Garamond","Playfair Display",Georgia,serif;--body:Inter,system-ui,sans-serif;--mono:"IBM Plex Mono",Menlo,monospace}
*{box-sizing:border-box;margin:0;padding:0}
html,body{overflow:hidden}
.c{position:relative;overflow:hidden;background:var(--cream);color:var(--ink);font-family:var(--body)}
.c.dark{background:var(--ink);color:var(--cream)}
.mono{font-family:var(--mono);letter-spacing:.24em;text-transform:uppercase}
.serif{font-family:var(--display);font-weight:500}
.gold{color:var(--gold)} .ox{color:var(--oxblood)}
.arch{border-radius:999px 999px 0 0; overflow:hidden}
.frame{position:absolute;border:2px solid var(--gold);pointer-events:none}
"""

def page(w, h, body, bg=""):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS} html,body{{width:{w}px;height:{h}px;{bg}}}</style></head><body>{body}</body></html>"

def shot(name, w, h, body, transparent=False):
    os.makedirs(HTML, exist_ok=True)
    hp = os.path.join(HTML, name.replace(".png", ".html"))
    open(hp, "w").write(page(w, h, body, "background:transparent" if transparent else ""))
    args = ["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
            f"--window-size={w},{h}", f"--screenshot={os.path.join(OUT, name)}", "file://" + hp]
    if transparent:
        args.insert(5, "--default-background-color=00000000")
    subprocess.run(args, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def L(f):
    return "file://" + os.path.join(LOGO, f)
def P(f):
    return "file://" + os.path.join(PLATES, f)

def profile(name, bg, logo, ring):
    body = f'''<div class="c" style="width:1080px;height:1080px;background:{bg};display:flex;align-items:center;justify-content:center">
      <div style="position:absolute;width:900px;height:900px;border-radius:50%;border:3px solid {ring};opacity:.55"></div>
      <img src="{L(logo)}" style="width:560px">
    </div>'''
    shot(name, 1080, 1080, body)

def banner_x(name, bg, logo, fg, plate):
    body = f'''<div class="c" style="width:1500px;height:500px;background:{bg};color:{fg}">
      <div style="position:absolute;left:0;top:0;bottom:0;width:900px;display:flex;flex-direction:column;justify-content:center;padding-left:110px">
        <img src="{L(logo)}" style="width:520px;align-self:flex-start">
        <div class="serif" style="font-size:64px;font-style:italic;margin-top:26px">Wear the painting.</div>
        <div class="mono" style="font-size:18px;margin-top:18px;opacity:.75">Savannah, GA</div>
      </div>
      <div class="arch" style="position:absolute;right:110px;top:60px;width:330px;height:440px">
        <img src="{P(plate)}" style="width:100%;height:100%;object-fit:cover;object-position:50% 20%">
      </div>
    </div>'''
    shot(name, 1500, 500, body)

def banner_fb(name):
    body = f'''<div class="c dark" style="width:1640px;height:624px">
      <img src="{P('12-carnaval-in-savannah.jpg')}" style="position:absolute;right:0;top:0;width:760px;height:624px;object-fit:cover;object-position:50% 25%;opacity:.9">
      <div style="position:absolute;right:560px;top:0;width:300px;height:624px;background:linear-gradient(to right,#1c1917,rgba(28,25,23,0))"></div>
      <div style="position:absolute;left:120px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center">
        <img src="{L('logo-primary-cream-1120w.png')}" style="width:560px">
        <div class="serif" style="font-size:70px;font-style:italic;margin-top:30px">Wear the painting.</div>
      </div>
    </div>'''
    shot(name, 1640, 624, body)

HIGHLIGHTS = [
    ("01-highlight-the-painting", "The Painting", "logo"),
    ("02-highlight-the-word", "The Word", "word"),
    ("03-highlight-the-craft", "The Craft", "craft"),
    ("04-highlight-the-people", "The People", "people"),
    ("05-highlight-catalog", "Catalog", "catalog"),
    ("06-highlight-waitlist", "Waitlist", "waitlist"),
]
ICONS = {
    "word": '<path d="M20 30 Q50 22 60 36 Q70 22 100 30 V92 Q70 84 60 96 Q50 84 20 92 Z"/><path d="M60 36 V96"/>',
    "craft": '<circle cx="60" cy="60" r="36"/><path d="M60 24 V36 M60 84 V96 M24 60 H36 M84 60 H96 M36 36 L44 44 M76 76 L84 84 M84 36 L76 44 M44 76 L36 84"/><path d="M60 44 L64 56 L76 60 L64 64 L60 76 L56 64 L44 60 L56 56 Z"/>',
    "people": '<circle cx="44" cy="48" r="14"/><circle cx="78" cy="52" r="11"/><path d="M20 92 Q22 68 44 68 Q66 68 68 92"/><path d="M66 92 Q68 74 80 74 Q94 74 98 92"/>',
    "catalog": '<rect x="28" y="22" width="64" height="78" rx="3"/><path d="M40 40 H80 M40 52 H80 M40 64 H68"/><path d="M60 74 L63 81 L70 82 L64 86 L66 93 L60 89 L54 93 L56 86 L50 82 L57 81 Z"/>',
    "waitlist": '<path d="M60 18 V70"/><path d="M40 52 L60 72 L80 52"/><path d="M28 84 V100 H92 V84"/>',
}

def highlight(name, label, icon):
    if icon == "logo":
        art = f'<img src="{L("mark-gold-512w.png")}" style="width:300px">'
    else:
        art = f'<svg viewBox="0 0 120 120" width="300" height="300" fill="none" stroke="#b08d3c" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</svg>'
    body = f'''<div class="c dark" style="width:1080px;height:1920px;display:flex;align-items:center;justify-content:center">
      <div style="position:absolute;top:560px;width:560px;height:680px;border:3px solid #b08d3c;border-radius:999px 999px 12px 12px;opacity:.6"></div>
      <div style="position:absolute;top:700px;display:flex;flex-direction:column;align-items:center">{art}
        <div class="mono" style="font-size:34px;margin-top:40px;color:#fbf7ee">{label}</div></div>
    </div>'''
    shot(name + ".png", 1080, 1920, body)

def post_product(name, w, h, story=False):
    top = 250 if story else 70
    img_h = 1180 if story else 800
    body = f'''<div class="c" style="width:{w}px;height:{h}px">
      <div style="position:absolute;left:70px;right:70px;top:{top}px;display:flex;justify-content:space-between;align-items:center">
        <img src="{L('logo-primary-ink-1120w.png')}" style="width:250px">
        <div class="mono" style="font-size:22px;color:#5c6656">[Scene no.]</div></div>
      <div class="arch" style="position:absolute;left:150px;right:150px;top:{top+110}px;height:{img_h}px;background:#e7dfd2">
        <img src="{P('01-lion-in-the-square.jpg')}" style="width:100%;height:100%;object-fit:cover;object-position:50% 15%"></div>
      <div style="position:absolute;left:70px;right:70px;top:{top+130+img_h}px;text-align:center">
        <div class="mono" style="font-size:22px;color:#7d1a25">Product spotlight</div>
        <div class="serif" style="font-size:{96 if story else 84}px;line-height:1;margin-top:16px">[Product name]</div>
        <div class="mono" style="font-size:22px;margin-top:18px;color:#5c6656">SKU [VLR-000] · [Fabric / finish] · [Price]</div>
        <div class="serif" style="font-size:40px;font-style:italic;margin-top:26px">[One specific detail worth a second look.]</div>
      </div>
      <div class="mono" style="position:absolute;left:70px;right:70px;bottom:{250 if story else 50}px;text-align:center;font-size:22px">[One CTA: e.g. Join the waitlist]</div>
    </div>'''
    shot(name, w, h, body)

def post_word(name, w, h, story=False):
    body = f'''<div class="c dark" style="width:{w}px;height:{h}px">
      <div class="frame" style="left:50px;right:50px;top:{230 if story else 50}px;bottom:{300 if story else 50}px;opacity:.7"></div>
      <div style="position:absolute;left:120px;right:120px;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
        <img src="{L('mark-gold-512w.png')}" style="width:150px">
        <div class="mono" style="font-size:22px;margin-top:40px;color:#b08d3c">The Word</div>
        <div class="serif" style="font-size:{92 if story else 80}px;line-height:1.08;margin-top:40px">[Short faith note or approved line.<br>Reference, not a sales line.]</div>
        <div class="serif" style="font-size:40px;font-style:italic;margin-top:50px;color:#e7dfd2">[Book 0:0]</div>
      </div>
      <div class="mono" style="position:absolute;left:0;right:0;bottom:{340 if story else 90}px;text-align:center;font-size:20px;opacity:.7">VALOR · Savannah</div>
    </div>'''
    shot(name, w, h, body)

def post_drop(name, w, h, story=False):
    body = f'''<div class="c" style="width:{w}px;height:{h}px;background:#e7dfd2">
      <img src="{P('05-the-puffer-breathes.jpg')}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.18">
      <div style="position:absolute;left:70px;right:70px;top:{250 if story else 70}px;display:flex;justify-content:space-between;align-items:center">
        <img src="{L('logo-primary-ink-1120w.png')}" style="width:250px"><div class="mono" style="font-size:22px;color:#7d1a25">Coming soon</div></div>
      <div style="position:absolute;left:90px;right:90px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center">
        <div class="mono" style="font-size:24px;color:#5c6656">[Drop name]</div>
        <div class="serif" style="font-size:{210 if story else 170}px;line-height:.95;margin-top:20px">[Day]<br><span style="font-style:italic">[Month]</span></div>
        <div style="width:220px;height:3px;background:#b08d3c;margin:44px 0"></div>
        <div class="serif" style="font-size:52px">[Pieces in the drop, named plainly.]</div>
      </div>
      <div class="mono" style="position:absolute;left:70px;right:70px;bottom:{250 if story else 60}px;font-size:22px;display:flex;justify-content:space-between"><span>[One CTA]</span><span>Wear the painting.</span></div>
    </div>'''
    shot(name, w, h, body)

def main():
    os.makedirs(OUT, exist_ok=True)
    profile("01-profile-cream.png", "#fbf7ee", "logo-stacked-ink-1440w.png", "#b08d3c")
    profile("02-profile-ink.png", "#1c1917", "logo-stacked-gold-1440w.png", "#b08d3c")
    profile("03-profile-oxblood.png", "#7d1a25", "logo-stacked-cream-1440w.png", "#fbf7ee")
    banner_x("04-banner-x-1500x500-ink.png", "#1c1917", "logo-primary-cream-1120w.png", "#fbf7ee", "05-the-puffer-breathes.jpg")
    banner_x("05-banner-x-1500x500-cream.png", "#fbf7ee", "logo-primary-ink-1120w.png", "#1c1917", "10-red-backpack-relief.jpg")
    banner_fb("06-banner-facebook-1640x624.png")
    for n, l, i in HIGHLIGHTS:
        highlight(n, l, i)
    post_product("07-post-product-spotlight-1080x1350.png", 1080, 1350)
    post_product("08-story-product-spotlight-1080x1920.png", 1080, 1920, True)
    post_word("09-post-the-word-1080x1350.png", 1080, 1350)
    post_word("10-story-the-word-1080x1920.png", 1080, 1920, True)
    post_drop("11-post-drop-announce-1080x1350.png", 1080, 1350)
    post_drop("12-story-drop-announce-1080x1920.png", 1080, 1920, True)
    print("social kit:", len([f for f in os.listdir(OUT) if f.endswith('.png')]), "PNGs")

if __name__ == "__main__":
    main()
