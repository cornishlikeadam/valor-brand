#!/usr/bin/env python3
"""Build VALOR 2027 Relaunch boards: magazine lookbook, investor board, homepage mock.
Local-only (no generation cost). Images referenced by absolute path for preview inlining.
"""
import os

R = "/Users/kjcornish/valor-work/valor-ugc-season2"
C45 = f"{R}/04-crops-4x5"
GEN = f"{R}/02-generated"
REFS = f"{R}/06-web-ref"
S1 = f"{R}/_sources/s1-frames"
os.makedirs(f"{R}/website-upgrade", exist_ok=True)

LOOKS = [
 ("01","FERRY BELL","Cropped indigo denim, gold-cross embroidery, wide-leg, halo cap","The bell rang first.","Heroes: Night Shift capsule — Denim program"),
 ("02","FOG RING","Oversized cherub knit, pleated wide trousers, tote","The fog made a ring.","Knit program — intarsia/printed cherub"),
 ("03","TWO SECONDS LATE","Black hoodie + workwear vest layering","His reflection was late.","Layering program — barber-shop night"),
 ("04","PAINT DRIPPED UP","Varsity remix, cargo shorts, knee socks","The paint dripped up.","Varsity program — street uniform"),
 ("05","STEAM LEFT FIRST","Green tracksuit + cropped puffer vest","Steam left first.","Tracksuit program — locker room"),
 ("06","THE JUKEBOX VOTED","Big VALOR sweatshirt, tailored wide trousers","The jukebox voted.","Core Built Different bridge piece"),
 ("07","RAN BACKWARD","Marble hoodie, headphones, baggy denim","The record ran back.","Marble program — relief print"),
 ("08","THE LADDER HELPED","Cream hoodie + long trench layering","The ladder helped.","Trench layering — library night"),
 ("09","ANSWERED FIRST","Black tech shell, utility crossbody","The stairs answered first.","Tech program — stairwell"),
 ("10","ARRANGED ITSELF","Angel knit, beanie, pleated skirt layer","The flowers arranged themselves.","Knit program — flower-shop back room"),
 ("11","RAINED UP","Espresso long coat, VALOR back print","One puddle rained up.","Coat program — rainy arcade"),
 ("12","THE SHADOW WORE IT FIRST","Bone Madonna hoodie tracksuit + ivory puffer","The shadow wore it first.","Hero look — rooftop, water tower"),
]
FILES = ["01-ferry-bell.jpg","02-laundromat-fog-ring.jpg","03-barber-late-reflection.jpg","04-busstop-paint-up.jpg","05-locker-steam-dove.jpg","06-diner-jukebox-voted.jpg","07-record-backward-vinyl.jpg","08-library-ladder-helped.jpg","09-stairwell-shadow-first.jpg","10-flower-bouquet-arch.jpg","11-arcade-rain-up.jpg","12-rooftop-halo-shadow.jpg"]

CSS = """
:root{--bone:#F6F2EA;--noir:#141416;--espresso:#4F3E32;--sand:#D6C8B5;--stone:#8C867E;--rust:#A3472E;--indigo:#63809A;--gilt:#CE9F6E}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--noir);color:var(--bone);font-family:Inter,Helvetica,Arial,sans-serif}
.mono{font-family:Menlo,monospace}
h1,h2{font-family:Didot,Georgia,serif;font-weight:400}
.k{font-family:Menlo,monospace;font-size:10px;letter-spacing:.35em;color:var(--gilt);text-transform:uppercase}
img{display:block;max-width:100%}
"""

def lookbook():
    looks_html = ""
    for (num,title,fit,hook,prog), f in zip(LOOKS, FILES):
        looks_html += f"""<section class="look"><div class="lnum">LOOK {num}</div><img src="{C45}/{f}" alt="{title}">
        <div class="lmeta"><h3>“{title}”</h3><p class="fit">{fit}</p><p class="hook">{hook}</p><p class="prog">{prog}</p>
        <p class="credit">VALOR — 2027 RELAUNCH · NIGHT SHIFT · Savannah, GA</p></div></section>"""
    s1 = "".join(f'<img src="{S1}/{n}.jpg" alt=""><p>{t}</p>' for n,t in [
        ("01-lion-in-the-square","01 THE LION IN THE SQUARE"),("02-throne-room","02 THRONE ROOM"),
        ("03-the-painting-walks","03 THE PAINTING WALKS"),("05-the-puffer-breathes","05 THE PUFFER BREATHES"),
        ("07-halo-at-practice","07 HALO AT PRACTICE"),("11-last-supper-table","11 THE LAST SUPPER TABLE")])
    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>VALOR — Magazine Lookbook · 2027 Relaunch · Night Shift</title><style>{CSS}
.wrap{{max-width:1100px;margin:auto;padding:56px 28px 90px}}
.cover{{text-align:center;padding:70px 0 54px;border-bottom:4px solid var(--gilt)}}
.cover h1{{font-size:88px;letter-spacing:.22em;margin:14px 0 0 .22em}}
.cover .issue{{font-family:Menlo,monospace;letter-spacing:.3em;font-size:11px;color:var(--sand);margin-top:18px}}
.stripes{{height:14px;margin:26px auto 0;max-width:520px;background:repeating-linear-gradient(-45deg,var(--gilt) 0 10px,var(--noir) 10px 20px)}}
.ed{{display:grid;grid-template-columns:1fr 1fr;gap:36px;padding:44px 0;border-bottom:1px solid #333}}
.ed p{{color:#cfc9bd;line-height:1.7;font-size:14px}} .ed h2{{font-size:34px;margin-bottom:12px}}
.grid2{{display:grid;grid-template-columns:1fr 1fr;gap:34px}}
.look{{border-top:6px solid var(--bone);padding-top:14px;margin-top:34px;background:#19181b;padding:16px}}
.lnum{{font-family:Menlo,monospace;letter-spacing:.3em;font-size:11px;color:var(--gilt);margin-bottom:12px}}
.lmeta h3{{font-family:Georgia,serif;font-style:italic;font-size:24px;margin:14px 0 8px}}
.fit{{color:#e8e2d4;line-height:1.55;font-size:13px}} .hook{{font-family:Menlo,monospace;color:var(--gilt);margin-top:8px;font-size:12px}}
.prog,.credit{{color:var(--stone);font-size:11px;margin-top:8px;line-height:1.5}}
.spread{{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:18px}}
.spread figure{{background:#19181b;padding:10px}} .spread p{{font-family:Menlo,monospace;font-size:9px;letter-spacing:.15em;color:var(--sand);margin-top:8px}}
table{{width:100%;border-collapse:collapse;font-size:12px;margin-top:16px}} th,td{{text-align:left;padding:8px;border-bottom:1px solid #333}} th{{font-family:Menlo,monospace;font-size:9px;letter-spacing:.2em;color:var(--gilt)}}
@media(max-width:800px){{.grid2,.ed,.spread{{grid-template-columns:1fr}} .cover h1{{font-size:52px}}}}
</style></head><body><div class="wrap">
<div class="cover"><div class="k">Valor Apparel Co. presents</div><h1>VALOR</h1><div class="stripes"></div>
<div class="issue">MAGAZINE LOOKBOOK · SEASON 02 “NIGHT SHIFT” · 2027 RELAUNCH · SAVANNAH, GA</div></div>
<section class="ed"><div><h2>Dress courage.</h2><p>Season 02 moves after dark. Same house, new light: ferry docks, laundromats, barbershops, bus stops, diners, record stores, library stacks, stairwells, flower rooms, rainy arcades, rooftops. New styles. New swag. One impossible thing per look — everything else boringly real.</p></div>
<div><p>“Wear the painting.” Renaissance print, marble relief and cherub knit worn as streetwear. Courage·Strength·Authority — our client’s words since day one, cut heavy for 2027. Every garment: heavyweight build, a hidden word, a mark that means something. <i>Soli Deo Gloria.</i></p>
<p style="margin-top:12px" class="mono">LOOKS 01–12 · EP.1 CARTOON WORLD · SEASON 1 PROOF · CHAPTER INDEX</p></div></section>
<h2 style="font-size:36px;margin:44px 0 6px">Night Shift — the looks</h2><div class="grid2">{looks_html}</div>
<h2 style="font-size:36px;margin:56px 0 12px">Ep.1 — “The Halo Won’t Turn Off”</h2>
<p style="color:#cfc9bd;line-height:1.7;font-size:14px;max-width:72ch">The media lane enters the lookbook: Kai and Eli in original adult animation — metaphysics, hermeneutics, young-adult questions with adult answers. Kai wears the Night Shift bone Madonna tracksuit throughout the series.</p>
<div class="spread">
<figure><img src="{REFS}/R1-kai-hero.jpg"><p>KAI — SERIES LEAD, NIGHT SHIFT BONE MADONNA TRACKSUIT</p></figure>
<figure><img src="{REFS}/R2-eli-mentor.jpg"><p>ELI — MENTOR, WORKSHOP DOORWAY</p></figure>
<figure><img src="{REFS}/R3-workshop-world.jpg"><p>WORLD — THE SIGNAL WORKSHOP</p></figure>
<figure><img src="{REFS}/R4-practice-world.jpg"><p>WORLD — NIGHT PRACTICE, HALO FLICKER</p></figure></div>
<h2 style="font-size:36px;margin:56px 0 12px">Season 1 proof — the films that built the world</h2>
<div class="spread">{s1}</div>
<h2 style="font-size:30px;margin:56px 0 6px">Chapter I index (core + premium architecture)</h2>
<p style="color:#cfc9bd;font-size:13px;line-height:1.6">Live core (Built Different, client pricing): hoodies from $50 · beanie $20 · bundles from $65. Premium capsule (Night Shift/Chapter band $95–$490, Atelier $1,200) carries the lookbook. Full line sheet, COGS and hidden-word placements in the investor package.</p>
<table><tr><th>Style</th><th>Band</th><th>SRP</th><th>Hidden word</th></tr>
<tr><td>Built Different Hoodie (core)</td><td>Core</td><td>$50+</td><td>JOS 1:9 program</td></tr>
<tr><td>Lion Tee</td><td>Core/Premium</td><td>$95</td><td>PSA 23:4</td></tr>
<tr><td>Breastplate Hoodie</td><td>Premium</td><td>$230</td><td>JOS 1:9</td></tr>
<tr><td>David Denim Jacket</td><td>Premium</td><td>$330</td><td>2SA 22:33</td></tr>
<tr><td>Shield Varsity</td><td>Premium</td><td>$490</td><td>EPH 6:12</td></tr>
<tr><td>S.D.G. Leather Jacket</td><td>Atelier</td><td>$1,200</td><td>REV 5:5</td></tr></table>
<p style="text-align:center;margin-top:54px" class="mono">VALOR · 2027 RELAUNCH · WEAR THE PAINTING · S.D.G.</p>
</div></body></html>"""
    open(f"{R}/lookbook.html","w",encoding="utf-8").write(doc)

def investor():
    imgs = "".join(f'<img src="{C45}/{f}"><p>{t}</p>' for (_,t,_,_,_),f in zip(LOOKS,FILES))
    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>VALOR — 2027 Relaunch · Investor Board</title><style>{CSS}
.wrap{{max-width:1180px;margin:auto;padding:52px 28px 90px}}
.hero{{display:grid;grid-template-columns:1.15fr .85fr;gap:36px;align-items:center;border-bottom:1px solid #333;padding-bottom:44px}}
h1{{font-size:64px;letter-spacing:.14em;margin:12px 0}} .lede{{color:#cfc9bd;line-height:1.7;font-size:15px}}
.pill{{display:inline-block;border:1px solid var(--gilt);padding:6px 10px;margin:4px;font-family:Menlo,monospace;font-size:9px;letter-spacing:.18em;color:var(--gilt)}}
h2{{font-size:32px;margin:52px 0 14px}} .grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}}
.card{{background:#19181b;border:1px solid #2c2c30;padding:12px}} .card p{{font-family:Menlo,monospace;font-size:9px;color:var(--sand);margin-top:8px;letter-spacing:.12em}}
table{{width:100%;border-collapse:collapse;font-size:12px}} th,td{{text-align:left;padding:9px;border-bottom:1px solid #333}} th{{font-family:Menlo,monospace;font-size:9px;letter-spacing:.2em;color:var(--gilt)}}
.note{{border:1px solid var(--gilt);padding:18px;line-height:1.65;font-size:13px;color:#e6dfd3;margin-top:14px}}
@media(max-width:900px){{.hero{{grid-template-columns:1fr}}.grid{{grid-template-columns:repeat(2,1fr)}}h1{{font-size:44px}}}}
</style></head><body><div class="wrap">
<div class="hero"><div><div class="k">Valor Apparel Co. — client upgrade</div><h1>2027 RELAUNCH</h1>
<p class="lede"><b>Creative proof leads. Business proof follows. Media multiplies both.</b> A live apparel brand (Built Different core, $50–$95) upgraded with a Night Shift premium capsule, magazine lookbook, human-shoot/samples/inventory execution plans, and a YouTube Bible AI film lane (real + original adult animation) that turns garments into stories.</p>
<div style="margin-top:16px"><span class="pill">12 S1 FILMS — PROOF</span><span class="pill">12 S2 LOOKS — NEW</span><span class="pill">EP.1 TRAILER — PRODUCED</span><span class="pill">$10 GEN BUDGET — LOGGED</span></div></div>
<img src="{C45}/01-ferry-bell.jpg" alt="Night Shift ferry look"></div>
<h2>Night Shift — Season 02 (new styles + swag)</h2><div class="grid">{imgs}</div>
<h2>The architecture</h2>
<table><tr><th>Layer</th><th>Offer</th><th>Price band</th><th>Role</th></tr>
<tr><td>Core</td><td>Built Different (client’s live line)</td><td>$50–$95</td><td>Volume, bundles, community</td></tr>
<tr><td>Premium capsule</td><td>Night Shift / Chapter I heroes</td><td>$95–$490</td><td>Margin, press, lookbook</td></tr>
<tr><td>Atelier</td><td>S.D.G. Leather Jacket</td><td>$1,200</td><td>Halo product, 20 units planned</td></tr>
<tr><td>Media</td><td>VALOR MY HEAD — Ep.1 “The Halo Won’t Turn Off”</td><td>Trailer + series slate</td><td>YouTube funnel into drop</td></tr></table>
<div class="note"><b>Drop 1 planning snapshot (estimates, confirm factory quotes):</b> 12 styles · 1,090 units · COGS ≈ $24,935 · full retail ≈ $163,485. Waitlist-gated tranches; no revenue claimed. Human shoot, samples, inventory buy, channel launch and ad spend are costed next-phase plans in production-plans.md — funded by the raise, not hidden inside the $10 generation budget.</div>
<h2>Red-team gate</h2><p class="lede">Seven expert lenses (investor · buyer · customer · producer · theologian · legal/IP · creative director) attacked this package; fix log and gates in redteam-scorecard.md. Approval only with every lens ≥7/10 and next-phase gates labelled honestly.</p>
<p style="margin-top:34px" class="mono">VALOR · 2027 RELAUNCH · DRESS COURAGE · S.D.G.</p>
</div></body></html>"""
    open(f"{R}/investor-board.html","w",encoding="utf-8").write(doc)

def homepage():
    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Valor Apparel Co. — 2027 Relaunch (Homepage Mock)</title><style>{CSS}
nav{{display:flex;justify-content:space-between;align-items:center;padding:18px 28px;border-bottom:1px solid #333;position:sticky;top:0;background:var(--noir)}}
nav .links{{display:flex;gap:22px;font-family:Menlo,monospace;font-size:11px;letter-spacing:.18em}} nav a{{color:var(--bone);text-decoration:none}}
.logo{{font-family:Didot,Georgia,serif;font-size:26px;letter-spacing:.3em}}
.hero{{position:relative}} .hero img{{width:100%;height:620px;object-fit:cover;object-position:center 30%}}
.hero .cap{{position:absolute;left:32px;bottom:32px;background:rgba(20,20,22,.82);padding:24px;max-width:540px}}
.hero h1{{font-size:52px;letter-spacing:.08em;margin:8px 0}} .btn{{display:inline-block;background:var(--gilt);color:#141416;padding:12px 20px;font-family:Menlo,monospace;font-size:11px;letter-spacing:.18em;margin-top:14px;text-decoration:none}}
.sec{{max-width:1180px;margin:auto;padding:56px 28px}} .grid3{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:18px}}
.prod{{background:#19181b;padding:14px}} .prod h3{{margin:12px 0 6px}} .price{{font-family:Menlo,monospace;color:var(--gilt)}}
@media(max-width:900px){{.grid3{{grid-template-columns:1fr}}.hero h1{{font-size:36px}}nav .links{{display:none}}}}
</style></head><body>
<nav><div class="logo">VALOR</div><div class="links"><span>HOME</span><span>BUILT DIFFERENT</span><span>NIGHT SHIFT — NEW</span><span>LOOKBOOK</span><span>EP.1 FILM</span><span>STORY</span></div><div class="mono" style="font-size:11px">CART (0)</div></nav>
<header class="hero"><img src="{C45}/01-ferry-bell.jpg" alt="">
<div class="cap"><div class="k">2027 Relaunch · Night Shift capsule</div><h1>Built Different.<br>After dark.</h1>
<p style="color:#d8d3c9;line-height:1.6">Premium hoodies from $50. New Night Shift pieces from $95. Courage·Strength·Authority — worn like it’s normal.</p>
<a class="btn" href="#">SHOP THE DROP</a> <a class="btn" href="#" style="background:transparent;color:var(--bone);border:1px solid var(--bone)">JOIN WAITLIST</a></div></header>
<section class="sec"><div class="k">Built Different — core (client’s live line, kept)</div><h2 style="font-size:36px;margin-top:10px">Courage. Strength. Authority.</h2>
<div class="grid3">
<div class="prod"><img src="{C45}/06-diner-jukebox-voted.jpg"><h3>Built Different Hoodie</h3><p class="price">FROM $50</p><p style="color:#b7b1a4;font-size:13px;margin-top:6px">Signature core hoodie. Mix & match 2, save with code at checkout.</p></div>
<div class="prod"><img src="{C45}/02-laundromat-fog-ring.jpg"><h3>Night Shift Cherub Knit</h3><p class="price">NEW · $190 BAND</p><p style="color:#b7b1a4;font-size:13px;margin-top:6px">Premium capsule knit. Heavyweight, hidden word inside.</p></div>
<div class="prod"><img src="{C45}/12-rooftop-halo-shadow.jpg"><h3>Night Shift Madonna Tracksuit</h3><p class="price">NEW · $230 BAND</p><p style="color:#b7b1a4;font-size:13px;margin-top:6px">Hero look from the magazine. Waitlist opens with Ep.1.</p></div></div></section>
<section class="sec" style="padding-top:0"><div class="k">Film lane</div><h2 style="font-size:36px;margin-top:10px">Ep.1 — “The Halo Won’t Turn Off”</h2>
<p style="color:#cfc9bd;line-height:1.7;max-width:70ch;margin-top:10px">Our animated series premiere + Season 1 live-action films live here. Watch, then join the waitlist — the drop follows the premiere.</p>
<img src="{REFS}/R1-kai-hero.jpg" style="margin-top:20px;max-width:420px" alt="Kai character"></section>
<footer style="border-top:1px solid #333;padding:28px;text-align:center" class="mono">VALOR APPAREL CO. · 2027 RELAUNCH · COURAGE-STRENGTH-AUTHORITY · S.D.G.</footer>
</body></html>"""
    open(f"{R}/website-upgrade/homepage-mock.html","w",encoding="utf-8").write(doc)

lookbook(); investor(); homepage()
print("wrote lookbook.html, investor-board.html, website-upgrade/homepage-mock.html")
