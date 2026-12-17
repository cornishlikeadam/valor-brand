#!/usr/bin/env python3
"""Fill lookbook/01-lookbook-print-a4.html with the plate, index and credits pages,
then export lookbook/01-lookbook-print-a4.pdf with headless Chrome (local, $0).

All copy is taken from catalog/valor-air-catalog.pdf scene pages. Catalog prices are
printed as catalog prices; the catalog itself calls the new-styles prices fictional.
Usage: python3 tools/build_lookbook.py   (from repo root)
"""
import html, os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LB = os.path.join(ROOT, "lookbook")
SRC = os.path.join(LB, "01-lookbook-print-a4.html")
PDF = os.path.join(LB, "01-lookbook-print-a4.pdf")
E = html.escape

# (no, plate file, location, title, description, in this look, [(product, sku, price)])
SCENES = [
 ("01","01-lion-in-the-square","Savannah, golden hour","Lion in the Square",
  "Our hero stands next to a stone lion. The lion is wearing sunglasses. Nobody asked why. Nobody will.",
  "The cream VALOR Madonna hoodie, black durag, maroon backpack strap, and a halo we did not charge extra for.",
  [("The Madonna Hoodie (Cream)","VLR-001","$98"),("Knotted Black Durag","VLR-002","$18")]),
 ("02","02-throne-room","The throne room","Throne Room",
  "He sits on a throne. He holds a lacrosse stick like a scepter and a phone like a decree.",
  "Cherub-print balaclava, black hoodie, gold sash worn diagonally, silver chain.",
  [("Cherub Balaclava (Putti Print)","VLR-010","$38"),("Gold Ceremonial Sash + Black Hoodie Set","VLR-011","$120")]),
 ("03","03-the-painting-walks","The museum","The Painting Walks",
  "The hoodie print is a painting. The man wearing it is in a museum. The painting, arguably, shops here now.",
  "The hero hoodie under gallery lighting, neon floor strips doing their best.",
  [("The Madonna Hoodie (Gallery Edition)","VLR-001G","$98"),("Knotted Black Durag (Museum Safe)","VLR-002","$18")]),
 ("04","04-market-day","Market day","Market Day",
  "Peaches, coins, a green tracksuit, and a vendor who has absolutely seen some things. Possibly several centuries of things.",
  "Green VALOR zip top with the NOT2L8 tote, the cherub balaclava at frame left, robes with a sash that means business.",
  [("NOT2L8 Market Tote (Cream Canvas)","VLR-020","$24"),("Vendor Robe & Burgundy Sash Set","VLR-021","$110")]),
 ("05","05-the-puffer-breathes","Studio, somehow","The Puffer Breathes",
  "A puffer jacket embossed with a roaring lion flanked by two angels, floating under a halo.",
  "One heroic puffer. It is breathing. We are not going to pretend otherwise.",
  [("Lion & Angels Relief Puffer (Cream)","VLR-030","$248")]),
 ("06","06-balaclava-bottle","The café","Balaclava Bottle",
  "A man in a black balaclava and VALOR tee contemplates a cream knit balaclava. For a bottle. Everyone is incognito.",
  "Black ribbed balaclava, gold VALOR NOT2L8 tee, and the world's most committed bottle cozy.",
  [("Knit Balaclava Bottle Cozy (Cream)","VLR-040","$22"),("Black Balaclava + VALOR Tee Combo","VLR-041","$70")]),
 ("07","07-halo-at-practice","Dawn practice","Halo at Practice",
  "Mist, a lacrosse field, and a halo hovering over a baseball cap like the sport itself has been blessed.",
  "Cream-and-black VALOR practice jersey, black cap, arm sleeve, and one green-jersey teammate passing through frame left.",
  [("VALOR Practice Jersey (Cream/Black)","VLR-050","$64"),("Black Cap + Floating Halo Combo","VLR-051","$35"),("Opponent Green Jersey (Relaxed Fit)","VLR-052","$64")]),
 ("08","08-the-arch-phone","Macro, extreme","The Arch Phone",
  "The phone case is a stone arch with stairs, statues, cherubs, and a glowing doorway. Your phone lives here now.",
  "The case. Just the case.",
  [("Cathedral Arch Phone Case (Stone Finish)","VLR-060","$44")]),
 ("09","09-socks-in-the-chapel","The chapel floor","Socks in the Chapel",
  "Cream ribbed socks printed edge-to-edge with a Renaissance painting, walking across old chapel stone like the floor requested it.",
  "The socks. Also red slides waiting in the background.",
  [("Renaissance Painting Crew Socks","VLR-070","$18"),("Red Chapel Slides","VLR-071","$32")]),
 ("10","10-red-backpack-relief","From behind","Red Backpack Relief",
  "The hero walks away from camera wearing a burgundy backpack with a cream relief sculpture of two classical figures. The backpack is carrying the conversation.",
  "Relief backpack, cream hoodie from the reverse angle, black durag knot.",
  [("Relief Sculpture Backpack (Burgundy)","VLR-080","$128")]),
 ("11","11-last-supper-table","Candlelit, wings","Last Supper Table",
  "Three friends in matching black VALOR shirts share glazed wings under a halo. The table is long, the mood is reverent.",
  "Black button shirts with gold compass-star embroidery, one QR sleeve patch, chains, hoops.",
  [("Compass-Star Button Shirt (Black/Gold)","VLR-090","$76"),("The Center Seat Shirt (Main Character Fit)","VLR-091","$76"),("QR Sleeve Patch (add-on)","VLR-092","$9")]),
 ("12","12-carnaval-in-savannah","Carnival, Savannah","Carnaval in Savannah",
  "Side profile, hands in pockets, Spanish moss overhead, church steeple behind him, lion in sunglasses bottom-left.",
  "Cream Madonna hoodie in motion, black baggy pants, black beanie.",
  [("The Madonna Hoodie (In Motion)","VLR-001","$98"),("The Altar Flat-Lay (bundle)","VLR-100","$194")]),
]
NEW = [
 ("13","13-new-lion-relief-puffer","Lion Relief Puffer on Her",("Lion & Angels Relief Puffer (Cream)","VLR-030N","$248")),
 ("14","14-new-throne-sash-midnight-mask","Throne Sash, Midnight Mask",("Gold Ceremonial Sash + Black Hoodie Set","VLR-011N","$120")),
 ("15","15-new-relief-backpack-square","Relief Backpack, Square Edition",("Relief Sculpture Backpack (Burgundy)","VLR-080N","$128")),
 ("16","16-new-halo-athlete-dawn-game","Halo Athlete, Dawn Game",("Practice jersey + halo cap combo","VLR-050N","$89 bundle")),
 ("17","17-new-candlelit-compass-shirt","Candlelit Compass Shirt",("Compass-Star Button Shirt (Black/Gold)","VLR-090N","$76")),
 ("18","18-new-madonna-hoodie-lion","Madonna Hoodie + Lion, Director's Cut",("The Madonna Hoodie (Cream)","VLR-001N","$98")),
 ("19","19-new-painting-socks-red-slides","Painting Socks + Red Slides",("Socks + slides bundle","VLR-070N","$50 bundle")),
 ("20","20-new-cafe-still-life","Café Still Life, Cozy + Case",("Bottle cozy + phone case bundle","VLR-040N","$66 bundle")),
]

TRIM = (''.join(
    f'<i class="tm v" style="{x};{y}"></i>' for x in ("left:3mm","right:3mm") for y in ("top:0","bottom:0")) +
    ''.join(f'<i class="tm h" style="{y};{x}"></i>' for y in ("top:3mm","bottom:3mm") for x in ("left:0","right:0")))

def folio(n, left="VALOR · Wear the painting."):
    return f'<div class="folio"><span>{left}</span><span>{n:02d}</span></div>'

def prod_rows(prods):
    return "".join(
        f'<div class="prod"><div><div class="nm">{E(nm)}</div><div class="sku">SKU {E(sku)}</div></div><div class="pr">{E(pr)}</div></div>'
        for nm, sku, pr in prods)

def scene_page(s, page_no):
    no, f, loc, title, desc, look, prods = s
    return f'''<section class="page plate">{TRIM}
  <div class="imgwrap"><img src="plates/{f}.jpg" alt="Scene {no}, {E(title)}"></div>
  <div class="txt">
    <div class="num">{no}</div>
    <div class="mono loc">{E(loc)}</div>
    <h2>{E(title)}</h2>
    <div class="desc">{E(desc)}</div>
    <div class="look"><b>In this look</b>{E(look)}</div>
    <div class="prods"><div class="hd">In the catalog</div>{prod_rows(prods)}</div>
  </div>
  {folio(page_no)}
</section>'''

def duo_col(n, side):
    no, f, title, (nm, sku, pr) = n
    return f'''<div class="col {side}">
    <div class="pic"><img src="plates/{f}.jpg" alt="New style {no}, {E(title)}"></div>
    <div class="mono k">New style {no}</div>
    <h3>{E(title)}</h3>
    <div class="prod"><div><div class="nm">{E(nm)}</div><div class="sku">SKU {E(sku)}</div></div><div class="pr">{E(pr)}</div></div>
  </div>'''

def duo_page(a, b, page_no, first):
    head = "<h2>New Styles</h2><div class=\"mono\" style=\"color:var(--sage)\">Other models, same universe</div>" if first else "<h2 style=\"font-style:italic\">New Styles</h2><div class=\"mono\" style=\"color:var(--sage)\">Continued</div>"
    return f'''<section class="page duo">{TRIM}
  <div class="hd">{head}</div>
  {duo_col(a,'l')}
  {duo_col(b,'r')}
  {folio(page_no)}
</section>'''

def index_page(page_no):
    rows = []
    for s in SCENES:
        for nm, sku, pr in s[6]:
            rows.append((sku, nm, pr, f"Scene {s[0]} · {s[3]}"))
    for n in NEW:
        nm, sku, pr = n[3]
        rows.append((sku, nm, pr, f"New style {n[0]}"))
    body = "".join(f'<tr><td class="sku">{E(a)}</td><td class="nm">{E(b)}</td><td class="r">{E(c)}</td><td>{E(d)}</td></tr>' for a, b, c, d in rows)
    return f'''<section class="page">{TRIM}
  <div class="safe">
    <div class="mono" style="color:var(--sage)">Back matter</div>
    <h2 style="font-size:40pt;margin-top:3mm">Product Index</h2>
    <table class="idx"><tr><th>SKU</th><th>Piece</th><th style="text-align:right">Catalog price</th><th>Seen in</th></tr>{body}</table>
    <p class="note">Prices are the VALOR AIR catalog prices, kept here for reference. The catalog describes its prices as part of the joke (\"prices are fictional\") and COMMERCE.md lists planning prices, not quotes. Nothing in this index is a sales record, a stock count or an offer.</p>
  </div>
  {folio(page_no)}
</section>'''

def credits_page(page_no):
    sw = [("Ink","#1c1917"),("Cream","#fbf7ee"),("Oxblood","#7d1a25"),("Gold","#b08d3c"),("Sage","#5c6656"),("Plaster","#e7dfd2")]
    sws = "".join(f'<div><i style="background:{h}"></i><span>{n}<br>{h.upper()}</span></div>' for n, h in sw)
    return f'''<section class="page credits">{TRIM}
  <div class="safe">
    <div class="mono" style="color:var(--sage)">Back matter</div>
    <h2 style="margin-top:3mm">Credits &amp; Print Notes</h2>
    <h3>Where the pictures come from</h3>
    <p>All 20 plates are frames extracted, unchanged, from <span class="mono" style="letter-spacing:.05em">catalog/valor-air-catalog.pdf</span>: the 12 scene frames (1080 × 1920) and the 8 "new styles" frames (896 × 1152). They come from the VALOR MY HEAD films set in Savannah. They are film frames, not photographs from a product shoot. No human shoot, fit sample or product photography has taken place yet.</p>
    <h3>Copy</h3>
    <p>Scene titles, descriptions and "in this look" lines are adapted from the catalog scene pages. Product names and SKUs follow the catalog.</p>
    <h3>People in the frames</h3>
    <p>The catalog describes its cast as film characters. Before any plate is printed or published, confirm the status of every face shown (generated or consented) and record it here: ______________________</p>
    <h3>Print specification</h3>
    <ul>
      <li>Trim size A4, 210 × 297 mm. Page size 216 × 303 mm, with 3 mm bleed on every edge and trim marks in the bleed.</li>
      <li>Type: Cormorant Garamond (display), Inter (text), IBM Plex Mono (SKUs, captions). All OFL.</li>
      <li>Resolution: plates are 1080 px wide, about 230 ppi at the printed plate width of 118 mm, and about 150 ppi for the new-styles frames at 89 mm. That is fine for a proof or digital review. A press run needs the full-resolution originals, which are not in this repo.</li>
      <li>Colour is RGB. Ask the printer to convert to their CMYK profile and request a proof before any run.</li>
    </ul>
    <h3>Palette (tokens.css)</h3>
    <div class="sw">{sws}</div>
    <h3>Status</h3>
    <p>Draft for owner review. Not approved for print. Logo direction (Halo Arch) is still a first draft per BRAND.md.</p>
    <p style="margin-top:8mm;font-family:var(--display);font-style:italic;font-size:15pt">Wear the painting.</p>
  </div>
  {folio(page_no)}
</section>'''

def main():
    src = open(SRC).read()
    # idempotent: everything between the markers is regenerated on each run
    head = src.split("<!--PLATES-START-->")[0]
    head = re.sub(r'<i class="tm [vh]" style="[^"]*"></i>', '', head)
    # cover gets trim marks too
    head = head.replace('<section class="page cover">', '<section class="page cover">' + TRIM)
    head = head.replace('<section class="page contents">', '<section class="page contents">' + TRIM)
    pages, p = [], 3
    for s in SCENES:
        pages.append(scene_page(s, p)); p += 1
    for i in range(0, len(NEW), 2):
        pages.append(duo_page(NEW[i], NEW[i+1], p, i == 0)); p += 1
    pages.append(index_page(p)); p += 1
    pages.append(credits_page(p))
    out = head + "<!--PLATES-START-->\n" + "\n".join(pages) + "\n<!--PLATES-END-->\n\n</body>\n</html>\n"
    open(SRC, "w").write(out)
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
                    "--no-pdf-header-footer", f"--print-to-pdf={PDF}", "file://" + SRC],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("pages written:", 2 + len(pages))

if __name__ == "__main__":
    main()
