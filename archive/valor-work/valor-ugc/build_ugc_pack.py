#!/usr/bin/env python3
"""VALOR UGC pack builder: shot-list CSV + scripts doc + content board HTML.
Run: python3 build_ugc_pack.py  (reads supplied index CSVs + images already copied/cropped)
"""
import csv, os, html

ROOT = "/Users/kjcornish/valor-work/valor-ugc"
A_IDX = f"{ROOT}/_supplied_extract/zipA_NOT2L8_marketing80/00-INDEX-80.csv"
B_IDX = f"{ROOT}/_supplied_extract/zipB_design80/00-INDEX-80.csv"

HOOKS = [
 "The lion said nothing.", "Wear the painting.", "He sat on a throne at practice.",
 "Nobody in Savannah cared.", "The hoodie blinked.", "A saint sold him peaches.",
 "The puffer is breathing.", "His halo would not turn off.", "The phone case opened.",
 "Socks walked into chapel.", "Stone figures waved at school.", "Wings at the last supper table.",
 "One impossible thing a day.", "Real place. Fake miracle. Deadpan face.",
 "This is not a costume. It is a uniform.", "Painted like a king. Priced like a hoodie.",
 "Marble, but make it streetwear.", "Savannah is the set.", "Drop Friday. When it is gone, it is gone.",
 "Vote: Madonna or lion next?",
]

# 8 generated hero concepts (prompt-ready; generation blocked - see PROMPTS file)
HEROES = [
 ("G1","Mirror GRWM — Madonna hoodie","01-mirror-grwm-madonna-hoodie","Mirror selfie / GRWM","His halo would not turn off.","Wear the painting.\n\nVALOR MY HEAD — Wear the painting.\nSavannah, GA. Drop info in bio.\nVote: Madonna or lion next?","zipB_design80/01-fits-40/01-madonna-halo-hoodie.jpg + zipA 01-mirror-sanctum-hoodie.jpg"),
 ("G2","Savannah street — cherub sweater","02-savannah-street-cherub-sweater","Street fit-check","Nobody in Savannah cared.","Real place. Fake miracle. Deadpan face.\n\nVALOR MY HEAD — Wear the painting.\nSavannah is the set.","zipB_design80/01-fits-40/07-angel-knit-sweater.jpg"),
 ("G3","Lacrosse practice — green jersey","03-lacrosse-practice-green-jersey","Sport / practice UGC","He sat on a throne at practice.","Painted like a king. Priced like a hoodie.\n\nVALOR MY HEAD — Wear the painting.\nSavannah, GA.","zipB_design80/01-fits-40/17-shepherd-lacrosse-jersey.jpg"),
 ("G4","Candlelit library — varsity","04-candle-varsity-library-detail","Detail / candlelight","The hoodie blinked.","One impossible thing a day.\n\nVALOR MY HEAD — Wear the painting.\nVote in comments: keep this piece or kill it?","zipA 05-ritual-candle-varsity.jpg + 06-lion-puffer-sanctum.jpg"),
 ("G5","Pop steps — magenta lion hoodie","05-pop-magenta-lion-steps","Pop colour street","The lion said nothing.","Marble, but make it streetwear.\n\nVALOR MY HEAD — Wear the painting.\nSavannah, GA. Drop info in bio.","zipA 21-magenta-lion-hoodie.jpg"),
 ("G6","Stained-glass back — street walk","06-stained-glass-bomber-back-street","Back-print street","Stone figures waved at school.","This is not a costume. It is a uniform.\n\nVALOR MY HEAD — Wear the painting.","zipA 14-stained-glass-chapel-jacket.jpg + zipB 11-saint-bomber-back.jpg"),
 ("G7","GRWM — pink dove tracksuit","07-grwm-pink-dove-tracksuit","GRWM / mirror","Socks walked into chapel.","Wear the painting.\n\nVALOR MY HEAD — Wear the painting.\nVote: dove or lion next?","zipA 26-pink-dove-tracksuit.jpg"),
 ("G8","Group sanctum — three friends","08-group-sanctum-friends","Group / sanctum","Wings at the last supper table.","Savannah is the set.\n\nVALOR MY HEAD — Wear the painting.\nDrop Friday. When it is gone, it is gone.","zipA 40-sanctum-group-fit.jpg + 09-cream-library-hoodie.jpg"),
]

def read_csv(p):
    with open(p, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def main():
    a_rows = read_csv(A_IDX)
    b_rows = read_csv(B_IDX)

    # ---- shot-list.csv
    with open(f"{ROOT}/shot-list.csv","w",newline="",encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id","source","name","category_or_pillar","file_supplied","format","hook_first_frame","caption","status"])
        for r in a_rows:
            n = int(r["No"])
            w.writerow([f"A{n:02d}","supplied-ZipA-UGC40",r["Name"],r["FlavorPillar"],
                        f"01-supplied-ugc-40/{r['UGCFitFile']}","9:16 (03-crops-9x16) + 4:5 (04-crops-4x5)",
                        HOOKS[(n-1) % len(HOOKS)],
                        f"{HOOKS[(n-1) % len(HOOKS)]}\n\nVALOR MY HEAD — Wear the painting.\nSavannah, GA. Drop info in bio.\nVote: keep this piece or kill it?",
                        "ready-to-post (supplied)"])
        for r in b_rows:
            n = int(r["No"])
            w.writerow([f"B{n:02d}","supplied-ZipB-design40",r["Name"],f"{r['Type']} · {r['Rarity']} · {r['Phrase']}",
                        f"_supplied_extract/zipB_design80/01-fits-40/{r['FitFile']}","portrait fit (see source dims)",
                        r["Phrase"], f"{r['Phrase']}\n\nVALOR MY HEAD — Wear the painting.\nSavannah, GA. Drop info in bio.",
                        "ready-to-post (supplied, editorial fit)"])
        for gid,name,slug,cat,hook,cap,ref in HEROES:
            w.writerow([gid,"generated-hero-prompt-ready",name,cat,f"02-generated-ugc/{slug}.jpg (pending)",
                        "9:16 prompt",hook,cap,"PROMPT-READY — generation blocked: Invalid credential (muse-image-2.0). Paid route priced, awaiting approval."])

    # ---- scripts-hooks-captions.md
    md = []
    md.append("# VALOR MY HEAD — UGC scripts, hooks & captions\n")
    md.append("Source system: supplied PDFs `01-VALOR-MY-HEAD-Brand-Pack.pdf`, `02-VALOR-MY-HEAD-Film-Prompt-Pack-60-Prompts.pdf`, `03-VALOR-MY-HEAD-Marketing-Content-Assets.pdf` (text extracted in `_supplied_extract/pdf-text/`). Weekly rhythm and UGC brief below are taken from PDF 03, not invented.\n")
    md.append("## Weekly rhythm (PDF 03)\nMon film · Tue detail/carousel · Wed Savannah street fit · Thu vote/story · Fri drop or product · Sat local shop / UGC · Sun recap + next tease.\n")
    md.append("Metric rule: saves + shares over likes. Hook rule: frame one is mid-action with the impossible thing. No logo intro, no slow fade. Caption rule: plain words, short lines, one question at the end.\n")
    md.append("## UGC creator brief (PDF 03, verbatim in substance)\n- Wear VMH in a normal place. Act normal.\n- One impossible thing only: halo, lion, painting prop.\n- Phone vertical, window light, no filter.\n- Hook in first 2 seconds. End on best frame.\n- Tag VMH + #WearThePainting. Best reposted every Sunday.\n")
    md.append("## 20 hooks (PDF 03)\n" + "\n".join(f"{i+1}. {h}" for i,h in enumerate(HOOKS)) + "\n")
    md.append("## Hero 8 — on-screen text + caption (prompt-ready generated set)\n")
    for gid,name,slug,cat,hook,cap,ref in HEROES:
        md.append(f"### {gid} · {name} ({cat})\nOn-screen: “{hook}”\n\nCaption:\n```\n{cap}\n```\nRefs: {ref}\n")
    md.append("## First 14 days posting order (supplied A40, 9:16 crops)\nDay1 A01 mirror sanctum · Day2 A21 magenta lion (pop) · Day3 A05 candle varsity (detail) · Day4 A06 lion puffer · Day5 A14 stained glass · Day6 A18 shepherd lacrosse · Day7 A40 group sanctum (Sunday recap) · Day8 A09 cream library · Day9 A26 pink dove · Day10 A12 crown halo · Day11 A07 gradient continuity · Day12 A17 angel wings backpack · Day13 A20 throne robe · Day14 A01-variant vote carousel (Madonna or lion — use B01 vs B02).\n")
    md.append("## Carousel templates (PDF 03)\nPainting→Product (6): hook photo, old painting, sketch/sample, detail close-up, wearing it in Savannah, vote/drop date. Kill the AI Look (6): plastic vs real skin, perfect vs window light, spotless vs worn, floaty vs weight, clone vs varied, final real frame. Savannah Set (5): place, impossible thing, deadpan locals, product detail, map pin + drop.\n")
    open(f"{ROOT}/scripts-hooks-captions.md","w",encoding="utf-8").write("\n".join(md))

    # ---- content-board.html
    supplied = sorted(os.listdir(f"{ROOT}/01-supplied-ugc-40"))
    hero_map = {  # slug -> supplied file shown as closest supplied hero
      "01-mirror-grwm-madonna-hoodie":"01-mirror-sanctum-hoodie.jpg",
      "02-savannah-street-cherub-sweater":None,
      "03-lacrosse-practice-green-jersey":"18-shepherd-lacrosse-dawn.jpg",
      "04-candle-varsity-library-detail":"05-ritual-candle-varsity.jpg",
      "05-pop-magenta-lion-steps":"21-magenta-lion-hoodie.jpg",
      "06-stained-glass-bomber-back-street":"14-stained-glass-chapel-jacket.jpg",
      "07-grwm-pink-dove-tracksuit":"26-pink-dove-tracksuit.jpg",
      "08-group-sanctum-friends":"40-sanctum-group-fit.jpg",
    }
    cards = []
    for gid,name,slug,cat,hook,cap,ref in HEROES:
        sf = hero_map[slug]
        img = f'<img src="{ROOT}/01-supplied-ugc-40/{sf}" alt="">' if sf else '<div class="noimg">Supplied hero: ZipB 07-angel-knit-sweater (see shot-list B07)</div>'
        cards.append(f"""<article class="card"><div class="ph">{img}<span class="badge">{gid} · PROMPT-READY</span></div>
        <div class="tx"><h3>{html.escape(name)}</h3><p class="cat">{html.escape(cat)}</p>
        <p class="hook">“{html.escape(hook)}”</p><p class="cap">{html.escape(cap).replace(chr(10),"<br>")}</p>
        <p class="ref">Refs: {html.escape(ref)}<br>Shown: supplied photo (generated version pending approval — see README pricing).</p></div></article>""")
    grid_items = "".join(f'<figure><img src="{ROOT}/01-supplied-ugc-40/{f}" alt="{html.escape(f)}"><figcaption>{html.escape(f)}</figcaption></figure>' for f in supplied)
    html_doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>VALOR MY HEAD — UGC Real Fashion Content</title><style>
:root{{--bone:#F6F2EA;--noir:#141416;--espresso:#4F3E32;--sand:#D6C8B5;--stone:#8C867E;--rust:#A3472E;--gilt:#CE9F6E}}
*{{box-sizing:border-box;margin:0}} body{{background:var(--noir);color:var(--bone);font-family:Inter,Helvetica,Arial,sans-serif}}
.wrap{{max-width:1280px;margin:auto;padding:48px 28px 80px}}
.k{{font-family:Menlo,monospace;font-size:10px;letter-spacing:.35em;color:var(--gilt);text-transform:uppercase}}
h1{{font-family:Didot,Georgia,serif;font-weight:400;font-size:52px;letter-spacing:.12em;margin:10px 0}}
.sub{{color:var(--sand);font-style:italic;font-family:Georgia,serif;font-size:19px}}
.meta{{display:flex;gap:18px;flex-wrap:wrap;margin:22px 0 8px;font-family:Menlo,monospace;font-size:10px;letter-spacing:.18em;color:var(--stone);text-transform:uppercase}}
h2{{font-family:Didot,Georgia,serif;font-weight:400;font-size:30px;margin:54px 0 18px;letter-spacing:.06em}}
p.lead{{color:#c9c4bb;max-width:75ch;line-height:1.6;font-size:14px}}
.heroes{{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}}
.card{{background:#1b1a1d;border:1px solid rgba(206,159,110,.4);border-radius:8px;overflow:hidden}}
.ph{{position:relative;aspect-ratio:4/5;overflow:hidden;background:#0e0e10}} .ph img{{width:100%;height:100%;object-fit:cover;display:block}}
.badge{{position:absolute;left:8px;top:8px;background:var(--gilt);color:#141416;font-family:Menlo,monospace;font-size:8px;letter-spacing:.12em;padding:4px 7px}}
.noimg{{display:grid;place-items:center;height:100%;padding:20px;text-align:center;color:var(--sand);font-size:12px}}
.tx{{padding:14px}} .tx h3{{font-size:15px;margin-bottom:4px}} .cat{{font-family:Menlo,monospace;font-size:9px;letter-spacing:.18em;color:var(--gilt);text-transform:uppercase}}
.hook{{font-family:Georgia,serif;font-style:italic;color:var(--sand);margin:8px 0}} .cap{{font-size:12px;color:#d8d3c9;line-height:1.5}} .ref{{font-size:10px;color:var(--stone);margin-top:8px;line-height:1.5}}
.grid40{{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}} .grid40 figure{{margin:0}} .grid40 img{{width:100%;aspect-ratio:4/5;object-fit:cover;display:block;border-radius:6px}}
figcaption{{font-family:Menlo,monospace;font-size:8px;color:var(--stone);margin-top:5px;word-break:break-all}}
.note{{border:1px solid var(--gilt);padding:20px;margin-top:18px;line-height:1.6;font-size:13px;color:#e6dfd3}}
@media(max-width:1000px){{.heroes{{grid-template-columns:repeat(2,1fr)}}.grid40{{grid-template-columns:repeat(3,1fr)}}}}
@media(max-width:560px){{.heroes{{grid-template-columns:1fr}}.grid40{{grid-template-columns:repeat(2,1fr)}}}}
</style></head><body><div class="wrap">
<div class="k">VALOR MY HEAD · Wear the painting · Savannah, GA</div>
<h1>UGC REAL FASHION CONTENT</h1>
<div class="sub">Phone-shot fits first. One impossible thing. Everything else boringly real.</div>
<div class="meta"><span>40 supplied UGC fits (Zip A)</span><span>40 design fits (Zip B)</span><span>9:16 + 4:5 crops ready</span><span>8 generated heroes prompt-ready</span></div>
<p class="lead">This board ships today from your supplied photos. The 8 hero concepts below are written as generation-ready prompts (saved verbatim in <b>02-generated-ugc/PROMPTS-8-hero-ugc.md</b>); the free image model failed with “Invalid credential” on all 8 attempts, so nothing here pretends to be generated. Shown photos are your supplied UGC fits. Approve the priced route in <b>00-README.md</b> and the 8 heroes generate immediately.</p>
<h2>The hero 8 — hook + caption per shot</h2><div class="heroes">{"".join(cards)}</div>
<div class="note"><b>Posting rhythm (your PDF 03):</b> Mon film · Tue detail/carousel · Wed Savannah street fit · Thu vote/story · Fri drop/product · Sat UGC · Sun recap. Full hooks, captions and 14-day order: <b>scripts-hooks-captions.md</b>. Every row: <b>shot-list.csv</b>.</div>
<h2>All 40 supplied UGC fits</h2><p class="lead">Originals in <b>01-supplied-ugc-40/</b> · 9:16 TikTok/Reels crops in <b>03-crops-9x16/</b> (1080×1920) · 4:5 feed crops in <b>04-crops-4x5/</b> (1080×1350).</p>
<div class="grid40" style="margin-top:18px">{grid_items}</div>
</div></body></html>"""
    open(f"{ROOT}/content-board.html","w",encoding="utf-8").write(html_doc)
    print("shot-list rows:", 40+40+8)
    print("wrote scripts-hooks-captions.md, content-board.html, shot-list.csv")

if __name__ == "__main__":
    main()
