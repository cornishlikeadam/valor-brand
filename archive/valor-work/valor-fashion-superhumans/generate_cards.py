#!/usr/bin/env python3
"""
VALOR - FASHION SUPERHUMANS - Series One
Generates the 40-card collectible set (cards.html + cards.json).

    python3 generate_cards.py

Card art is procedural vector heraldry (no external images): every card
gets a unique sigil built from its type motif, seeded variation, and the
VALOR sword-cross at the centre.
"""
import json
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------ types
TYPES = {
    "VOLT":  {"color": "#CE9F6E", "sport": "TRACK & SPEED",  "numeral": "I"},
    "FLAME": {"color": "#A3472E", "sport": "COURT & HEAT",   "numeral": "II"},
    "TIDE":  {"color": "#63809A", "sport": "WATER",          "numeral": "III"},
    "STONE": {"color": "#A68C71", "sport": "FIELD & STRENGTH","numeral": "IV"},
    "GALE":  {"color": "#D6C8B5", "sport": "AIR & FLIGHT",   "numeral": "V"},
    "IRON":  {"color": "#8E929B", "sport": "COMBAT",         "numeral": "VI"},
    "LUMEN": {"color": "#F6F2EA", "sport": "LIGHT & PRECISION","numeral": "VII"},
    "SHADE": {"color": "#8D7FA8", "sport": "STREET",         "numeral": "VIII"},
}
TYPE_ORDER = list(TYPES)

# weakness / resistance ring
WEAK = {
    "VOLT":  ("STONE", "IRON"),
    "FLAME": ("TIDE", "GALE"),
    "TIDE":  ("GALE", "FLAME"),
    "STONE": ("IRON", "VOLT"),
    "GALE":  ("STONE", "TIDE"),
    "IRON":  ("VOLT", "STONE"),
    "LUMEN": ("SHADE", "SHADE"),
    "SHADE": ("LUMEN", "LUMEN"),
}

RARITY = {
    "common": {"sym": "●", "label": "COMMON"},
    "rare":   {"sym": "◆", "label": "RARE"},
    "ultra":  {"sym": "★", "label": "ULTRA"},
    "legend": {"sym": "✦", "label": "LEGEND"},
    "secret": {"sym": "✠", "label": "SECRET"},
}

# ------------------------------------------------------------- characters
# num, name, epithet, sport, type, rarity, stats(pwr,spd,sty,fth), fit,
# ability name, ability text, verse
CH = [
 (1,  "KAI SPEEDWELL", "The Relay Saint", "4×100 RELAY", "VOLT", "common", (54,96,82,84),
  "Bone compression set, gilt piping, Mercy sprint spikes, relay baton carried like a staff.",
  "BATON PASS", "Share your SPD bonus with one ally.", "ISA 40:31"),
 (2,  "NYX BOLT", "The Hurdle Witch", "110M HURDLES", "VOLT", "rare", (61,92,88,72),
  "Noir bodysuit, rust chest band, hurdle-cleat boots, star pins in braided hair.",
  "CLEAN LEAP", "Ignores one hazard per turn.", "PSA 18:33"),
 (3,  "ZION VOLT", "The Starter", "BLOCK START", "VOLT", "ultra", (58,90,91,82),
  "Ivory starter jacket, gilt whistle, sand track pants, clipboard of names.",
  "ON YOUR MARK", "All allies gain +10 SPD in round one.", "1CO 9:24"),
 (4,  "RUA FLASH", "The Marathon Monk", "MARATHON", "VOLT", "rare", (62,84,76,95),
  "Layered sand mesh, scripture armband, stone trainers, prayer beads at the wrist.",
  "ENDURANCE", "Never loses SPD in late rounds.", "HEB 12:1"),
 (5,  "SKYE CIRCUIT", "The Anchor", "4×100 ANCHOR", "VOLT", "legend", (66,99,93,88),
  "Indigo speed dress, gilt baton, bone spikes, number 40 pinned to the chest.",
  "ANCHOR LEG", "+25 SPD when acting last.", "PHP 3:14"),

 (6,  "MALACHI HEAT", "The Court Prophet", "POINT GUARD", "FLAME", "rare", (74,88,90,86),
  "Espresso jersey stitched 6:10, gold chain cross, court shorts, low tops.",
  "CROSSOVER WORD", "Swap places with an enemy.", "EPH 6:10"),
 (7,  "COACH SOL", "The Timeout", "HEAD COACH", "FLAME", "ultra", (40,55,92,96),
  "Tailored espresso track suit, whistle, clipboard, bone sneakers.",
  "TIMEOUT", "Stop all action once per game.", "PRO 3:5"),
 (8,  "VERA FLAME", "The Three-Point Nun", "SHOOTING GUARD", "FLAME", "legend", (78,82,95,98),
  "Rust warm-up jacket, veil-hood, high-top Gospel sneakers, one gold ring.",
  "DEEP THREE", "Scores from anywhere on the court.", "LUK 1:38"),
 (9,  "TITUS DUNK", "The Rim Breaker", "CENTER", "FLAME", "common", (95,68,74,70),
  "Sand jersey, reinforced knee sleeves, gilt armbands, taped wrists.",
  "POSTER", "+30 PWR on a dunk.", "2SA 22:34"),
 (10, "JUNE BUCKETS", "The And-One", "SMALL FORWARD", "FLAME", "common", (80,83,84,76),
  "Bone hoodie dress, court shorts, indigo shoes, headband.",
  "AND-ONE", "Scores again after being blocked.", "ECC 9:11"),

 (11, "NOAH TIDE", "The Swimmer", "BUTTERFLY", "TIDE", "rare", (70,86,80,84),
  "Indigo tech suit, gilt swim cap, bone goggles, towel worn like a mantle.",
  "SECOND WIND", "Recovers once when exhausted.", "ISA 43:2"),
 (12, "MARA SURF", "The Wave Reader", "SURFING", "TIDE", "ultra", (64,82,92,88),
  "Sand wetsuit, rust rash guard, board named Psalm, salt-crusted hair.",
  "RIDE", "Ignores TIDE damage.", "PSA 93:4"),
 (13, "JACE DIVE", "The Platform", "DIVING", "TIDE", "common", (60,78,94,74),
  "Bone dive brief with gilt trim, towel cape, ear plugs on a cord.",
  "PERFECT ENTRY", "Zero splash: +20 STY on success.", "MAT 14:29"),
 (14, "COACH BROOK", "The Current", "WATER POLO COACH", "TIDE", "rare", (52,63,78,90),
  "Whistle, sand polo shirt, visor, rolled rulebook in the back pocket.",
  "CURRENT", "Push an enemy one space.", "AMO 5:24"),
 (15, "LYDIA PORT", "The Merchant", "OPEN WATER", "TIDE", "ultra", (56,80,88,86),
  "Indigo swim skirt, gold bangles, waterproof pouch of tokens.",
  "GOODS", "Draw one card.", "ACT 16:14"),

 (16, "ELI STRONG", "The Fullback", "FOOTBALL", "STONE", "common", (90,72,68,78),
  "Espresso jersey, sand pads, bone cleats, chin strap loose.",
  "BREAK TACKLE", "Ignores one hold.", "PSA 37:23"),
 (17, "DEACON MOSS", "The Line", "DEFENSIVE TACKLE", "STONE", "rare", (96,58,70,82),
  "Noir jersey with a gilt cross at the chest, grass-stained pants, gloves.",
  "WALL", "Enemies cannot pass while he stands.", "NEH 4:14"),
 (18, "HANA STONE", "The Lifter", "WEIGHTLIFTING", "STONE", "ultra", (99,60,82,80),
  "Bone singlet, rust belt, chalked grip, hair in a topknot.",
  "DEADLIFT", "Cannot be moved against her will.", "ISA 40:29"),
 (19, "ROCK SAMSON", "The Cornerstone", "STRONGMAN", "STONE", "legend", (98,55,76,90),
  "Sand work jacket, thick leather belt, stone gloves, a boulder under one arm.",
  "FOUNDATION", "Allies cannot fall below 1 SPIRIT.", "PSA 118:22"),
 (20, "MIRIAM MOUNTAIN", "The Climber", "BOULDERING", "STONE", "rare", (82,74,79,83),
  "Indigo cargo pants, chalk bag, carabiners, wool beanie.",
  "ASCEND", "Ignores height.", "HAB 3:19"),

 (21, "ASA WIND", "The Sailor", "SAILING", "GALE", "common", (55,85,76,79),
  "Bone sailing jacket, indigo deck shorts, rope bracelet, deck shoes.",
  "TAILWIND", "+10 SPD to all allies in open space.", "JHN 3:8"),
 (22, "ZORA SKY", "The High Jump", "HIGH JUMP", "GALE", "rare", (68,88,84,74),
  "Sand jump suit, gold hair tie, spikes, paper bib number.",
  "FLOAT", "Hovers for one round.", "DEU 33:27"),
 (23, "LEO KITE", "The Skate Prophet", "SKATEBOARD", "GALE", "ultra", (66,90,96,72),
  "Oversized bone tee with a hidden word, baggy denim, worn shoes, beanie.",
  "KICKFLIP", "Redirects an attack.", "PSA 119:105"),
 (24, "NINA GALE", "The Spike", "VOLLEYBALL", "GALE", "common", (78,80,82,76),
  "Bone jersey, rust knee pads, ankle braces, chalked hands.",
  "ACE", "First serve cannot be returned.", "ROM 8:37"),
 (25, "OBI AIR", "The Glider", "PARAGLIDING", "GALE", "common", (50,84,78,80),
  "Sand-and-rust windbreaker, harness, helmet with a cross sticker.",
  "GLIDE", "Evades one attack.", "PSA 55:6"),

 (26, "JABEZ IRON", "The Boxer", "BOXING", "IRON", "rare", (88,84,74,78),
  "Rust trunks, bone hand wraps, mouthguard, weathered gloves.",
  "JAB LOCK", "Cannot be countered.", "2TI 4:7"),
 (27, "SIFU STEEL", "The Martial Artist", "KUNG FU", "IRON", "legend", (86,82,88,92),
  "Espresso gi, sand belt, bamboo staff, topknot.",
  "COUNTER", "Returns half of any damage.", "PRO 4:12"),
 (28, "GRACE FENCE", "The Fencer", "FENCING", "IRON", "ultra", (70,92,94,76),
  "Bone fencing jacket, gilt mask, glove, foil named Grace.",
  "PARRY-RIPOSTE", "Blocks, then strikes.", "HEB 4:12"),
 (29, "TOMA WRESTLE", "The Grappler", "WRESTLING", "IRON", "common", (90,72,66,76),
  "Indigo singlet, headgear, wrestling shoes, towel around the neck.",
  "HOLD", "Pins an enemy until the next turn.", "GEN 32:28"),
 (30, "HOPE BEAM", "The Gymnast", "BALANCE BEAM", "IRON", "rare", (66,86,95,80),
  "Sand leotard, chalk dust, gilt ribbon, grips.",
  "BALANCE", "Cannot be knocked down.", "PSA 139:14"),

 (31, "DAWN ACE", "The Server", "TENNIS", "LUMEN", "rare", (74,84,92,78),
  "Bone tennis dress, gilt racquet, visor, sweatband.",
  "ACE", "Serve cannot be returned once per game.", "PHP 4:13"),
 (32, "PARSIFAL GREEN", "The Fifth Tee", "GOLF", "LUMEN", "common", (62,60,84,82),
  "Espresso polo, sand trousers, visor, glove, gold ball marker.",
  "TEE SHOT", "Always goes first.", "PSA 23:2"),
 (33, "CY CYCLONE", "The Peloton", "CYCLING", "LUMEN", "ultra", (80,94,78,74),
  "Rust jersey, aero helmet, bone bike, gloves.",
  "PACE LINE", "Allies drafting gain +10 SPD.", "GAL 6:9"),
 (34, "IVY ICE", "The Spin", "FIGURE SKATING", "LUMEN", "legend", (62,88,99,86),
  "Indigo skate dress with a gilt hem, bone skates, rhinestone cross pin.",
  "SPIN", "Reflects one attack back.", "PSA 51:10"),
 (35, "NOEL LIGHT", "The Torch", "TORCHBEARER", "LUMEN", "ultra", (58,80,90,98),
  "Bone track suit with gilt flame piping, torch, laurel at the collar.",
  "CARRY THE FIRE", "All allies gain +5 FTH.", "JHN 1:5"),

 (36, "SHADOW JAMES", "The Streetball Hustler", "STREETBALL", "SHADE", "common", (76,86,88,62),
  "Noir hoodie, sand shorts, worn sneakers, single chain.",
  "HESITATION", "Freezes an enemy for one beat.", "1CO 9:26"),
 (37, "LILITH NIGHT", "The Freeze", "BREAKDANCE", "SHADE", "rare", (58,88,96,70),
  "Oversized tee, cargo pants, backward cap, fingerless gloves.",
  "FREEZE", "Cannot be moved while posing.", "PSA 149:3"),
 (38, "ONYX REED", "The Vault", "PARKOUR", "SHADE", "ultra", (72,96,90,76),
  "Noir techwear, chest rig, running shoes, wrapped knuckles.",
  "VAULT", "Ignores walls.", "PRO 4:12"),
 (39, "VEX SKATE", "The Roller", "ROLLER SKATING", "SHADE", "common", (56,90,92,66),
  "Short shorts, tube socks, roller skates, headphones.",
  "SLIDE", "Moves anywhere in a straight line.", "ECC 3:4"),

 (40, "THE ARMORBEARER", "Valor Himself", "THE WHOLE ARMOR", "LUMEN", "secret", (99,90,99,99),
  "Full gilt armor, sword-cross on the shield, bone cape, helmet with a cross mount.",
  "WHOLE ARMOR", "All types +10. To summon him, every hidden word in the set must be read aloud.",
  "EPH 6:11"),
]


def stats_tuple(c):
    return c[6]


def spirit(c):
    s = c[6]
    return int(sum(s) / 4)


# ------------------------------------------------------------------ sigil
CROSS = ('<path d="M50 2l5 7-5 7-5-7z"/><path d="M46 16h8v21h-8z"/>'
         '<path d="M16 37h68v7H16z"/><path d="M46 44h8v68l-4 21-4-21z"/>')


def motif(t, c, rnd):
    """Type-specific geometry for the emblem, centred on 150,150."""
    if t == "VOLT":
        pts = []
        x, y = 55, 215
        pts.append((x, y))
        while x < 250:
            x += rnd.randint(30, 55)
            y += rnd.choice([-55, -30, 30, 55])
            pts.append((x, max(60, min(250, y))))
        p = " ".join(f"{a} {b}" for a, b in pts)
        return (f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="2" stroke-opacity=".75"/>'
                f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="7" stroke-opacity=".10"/>')
    if t == "FLAME":
        out = []
        for i, dx in enumerate((-46, 0, 46)):
            x = 150 + dx
            out.append(f'<path d="M{x} 240 C{x-32} 205 {x+34} 185 {x} 140 '
                       f'C{x-20} 118 {x+22} 100 {x} 66" fill="none" stroke="{c}" '
                       f'stroke-width="{2 if i == 1 else 1.4}" stroke-opacity=".75"/>')
        return "".join(out)
    if t == "TIDE":
        out = []
        for y in (110, 150, 190):
            out.append(f'<path d="M40 {y} Q 70 {y-22} 100 {y} T 160 {y} T 220 {y} T 260 {y}" '
                       f'fill="none" stroke="{c}" stroke-width="1.7" stroke-opacity=".75"/>')
        return "".join(out)
    if t == "STONE":
        return (f'<path d="M35 235 L105 135 L140 190 L178 112 L265 235 Z" fill="none" '
                f'stroke="{c}" stroke-width="1.8" stroke-opacity=".8"/>'
                f'<path d="M105 135 L120 235 M178 112 L192 235" stroke="{c}" stroke-width="1" stroke-opacity=".35"/>')
    if t == "GALE":
        return (f'<path d="M60 190 C 60 140 150 130 170 170 C 190 210 120 240 100 200" '
                f'fill="none" stroke="{c}" stroke-width="1.8" stroke-opacity=".8"/>'
                f'<path d="M240 110 C 240 160 150 170 130 130 C 110 90 180 60 200 100" '
                f'fill="none" stroke="{c}" stroke-width="1.8" stroke-opacity=".55"/>')
    if t == "IRON":
        out = []
        for r in (96, 74):
            pts = []
            for i in range(6):
                import math
                a = math.pi / 3 * i - math.pi / 6
                pts.append(f"{150 + r * math.cos(a):.1f} {150 + r * math.sin(a):.1f}")
            out.append(f'<polygon points="{" ".join(pts)}" fill="none" stroke="{c}" stroke-width="1.6" stroke-opacity=".7"/>')
        return "".join(out)
    if t == "LUMEN":
        return (f'<path d="M150 55 L162 138 L245 150 L162 162 L150 245 L138 162 L55 150 L138 138 Z" '
                f'fill="none" stroke="{c}" stroke-width="1.6" stroke-opacity=".9"/>'
                f'<circle cx="150" cy="150" r="60" fill="none" stroke="{c}" stroke-width="1" stroke-opacity=".4"/>')
    if t == "SHADE":
        out = []
        for i, r in enumerate((110, 86, 62)):
            rot = 45 if i % 2 else 0
            out.append(f'<rect x="{150-r}" y="{150-r}" width="{2*r}" height="{2*r}" '
                       f'transform="rotate({rot} 150 150)" fill="none" stroke="{c}" '
                       f'stroke-width="1.4" stroke-opacity="{0.7 - i * 0.15}"/>')
        return "".join(out)
    return ""


def sigil(c):
    num, t = c[0], c[4]
    rnd = random.Random(num * 9173)
    col = TYPES[t]["color"]
    parts = [f'<svg viewBox="0 0 300 300" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">']
    # dotted ground
    parts.append(f'<g fill="{col}" opacity=".16">')
    for gx in range(30, 280, 24):
        for gy in range(30, 280, 24):
            if (gx + gy + num) % 3 == 0:
                parts.append(f'<circle cx="{gx}" cy="{gy}" r="1"/>')
    parts.append("</g>")
    # rays
    n = rnd.choice([12, 16, 24])
    parts.append(f'<g stroke="{col}" stroke-opacity=".14" stroke-width="1">')
    for i in range(n):
        parts.append(f'<line x1="150" y1="150" x2="150" y2="12" transform="rotate({360 / n * i + rnd.randint(0, 9)} 150 150)"/>')
    parts.append("</g>")
    # rings
    for r in (122, 100, 78):
        dash = rnd.choice(["", "2 6", "8 5", "1 4"])
        parts.append(f'<circle cx="150" cy="150" r="{r}" fill="none" stroke="{col}" '
                     f'stroke-opacity=".5" stroke-width="1" stroke-dasharray="{dash}"/>')
    # tick bezel
    parts.append(f'<g stroke="{col}" stroke-opacity=".6">')
    for i in range(60):
        ln = 8 if i % 5 == 0 else 4
        parts.append(f'<line x1="150" y1="24" x2="150" y2="{24 + ln}" transform="rotate({i * 6} 150 150)"/>')
    parts.append("</g>")
    # type motif
    parts.append(motif(t, col, rnd))
    # central cross-sword
    parts.append(f'<g transform="translate(120 96) scale(0.6)" fill="{col}">{CROSS}</g>')
    # orbit dots
    for _ in range(rnd.randint(3, 6)):
        import math
        a = rnd.uniform(0, math.tau)
        r = rnd.choice([100, 122])
        parts.append(f'<circle cx="{150 + r * math.cos(a):.1f}" cy="{150 + r * math.sin(a):.1f}" r="2.4" fill="{col}"/>')
    parts.append("</svg>")
    return "".join(parts)


# ------------------------------------------------------------------- card
def bar(v):
    return f'<span class="bar"><i style="width:{v}%"></i></span>'


def card_html(c):
    num, name, epithet, sport, t, rar = c[:6]
    pwr, spd, sty, fth = c[6]
    fit, ab, abt, verse = c[7:11]
    tc = TYPES[t]
    r = RARITY[rar]
    weak, resist = WEAK[t]
    holo = " holo" if rar in ("ultra", "legend") else ""
    secret = " secret" if rar == "secret" else ""
    return f"""
<article class="card r-{rar}{holo}{secret}" style="--tc:{tc['color']}" id="c{num:02d}">
  <div class="frame">
    <header class="head">
      <div class="name">{name}</div>
      <div class="spirit"><span>SPIRIT</span> <b>{spirit(c)}</b></div>
    </header>
    <div class="subhead">
      <span class="epithet">{epithet}</span>
      <span class="tchip">{t} · {sport}</span>
    </div>
    <figure class="art">
      <div class="sigil">{sigil(c)}</div>
      <div class="ghost">{num:02d}</div>
      <div class="artmeta"><span>VAL-{num:03d}</span><span>S1</span></div>
    </figure>
    <section class="fit">
      <h4>THE FIT</h4>
      <p>{fit}</p>
    </section>
    <section class="ability">
      <h4><b>ABILITY</b> {ab}</h4>
      <p>{abt}</p>
    </section>
    <div class="weak">WEAKNESS ▸ {weak} &nbsp;·&nbsp; RESIST ▸ {resist}</div>
    <footer class="stats">
      <div><span>PWR</span>{bar(pwr)}<b>{pwr}</b></div>
      <div><span>SPD</span>{bar(spd)}<b>{spd}</b></div>
      <div><span>STY</span>{bar(sty)}<b>{sty}</b></div>
      <div><span>FTH</span>{bar(fth)}<b>{fth}</b></div>
    </footer>
    <div class="base">
      <span>{r['sym']} {r['label']}</span>
      <span class="hwb">HIDDEN WORD ▸ {verse}</span>
      <span>#{num:02d}/40</span>
    </div>
  </div>
</article>"""


# ------------------------------------------------------------------- page
CSS = """
:root{
  --bone:#F6F2EA; --noir:#141416; --espresso:#4F3E32; --sand:#D6C8B5;
  --stone:#8C867E; --rust:#A3472E; --indigo:#63809A; --gilt:#CE9F6E;
  --serif:"Didot","Bodoni 72","Playfair Display",Georgia,serif;
  --edit:"Cormorant Garamond",Baskerville,Georgia,serif;
  --sans:"Helvetica Now Text","Inter","Helvetica Neue",Arial,sans-serif;
  --mono:"IBM Plex Mono","SF Mono",Menlo,monospace;
}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--noir);color:var(--bone);font-family:var(--sans);-webkit-font-smoothing:antialiased;
  background-image:radial-gradient(1200px 500px at 50% -10%, rgba(206,159,110,.08), transparent 60%);}
.wrap{max-width:1440px;margin:0 auto;padding:0 32px}
a{color:inherit}

/* masthead */
header.mast{padding:96px 0 56px;text-align:center;border-bottom:1px solid rgba(246,242,234,.12)}
header.mast .k{font-family:var(--mono);font-size:10px;letter-spacing:.42em;color:var(--gilt);text-transform:uppercase}
header.mast h1{font-family:var(--serif);font-weight:400;font-size:clamp(44px,7vw,92px);letter-spacing:.18em;margin:.18em 0 0 .18em;line-height:1}
header.mast .sub{font-family:var(--edit);font-style:italic;font-size:22px;color:var(--sand);margin-top:16px}
header.mast .meta{margin-top:30px;display:flex;gap:26px;justify-content:center;flex-wrap:wrap;
  font-family:var(--mono);font-size:9px;letter-spacing:.3em;text-transform:uppercase;color:var(--stone)}

/* intro panel */
.intro{display:grid;grid-template-columns:1.2fr 1fr 1fr;gap:0;border-bottom:1px solid rgba(246,242,234,.12)}
.intro > div{padding:34px 30px;border-right:1px solid rgba(246,242,234,.12)}
.intro > div:last-child{border-right:0}
.intro h3{font-family:var(--serif);font-weight:400;font-size:22px;margin-bottom:8px}
.intro p{font-size:12px;line-height:1.6;color:#c9c4bb;max-width:44ch}
.intro .k{font-family:var(--mono);font-size:9px;letter-spacing:.3em;color:var(--gilt);text-transform:uppercase;margin-bottom:10px}
.intro ul{list-style:none;font-size:12px;color:#c9c4bb}
.intro li{display:flex;gap:10px;margin-bottom:6px}
.intro li b{font-family:var(--mono);font-size:10px;color:var(--gilt);min-width:74px;letter-spacing:.1em}

/* type section */
.sect{padding:64px 0 24px;border-bottom:1px solid rgba(246,242,234,.1)}
.sect-head{display:flex;align-items:baseline;gap:20px;margin-bottom:34px}
.sect-head .num{font-family:var(--serif);font-size:56px;color:var(--stone);line-height:1}
.sect-head h2{font-family:var(--serif);font-weight:400;font-size:34px;letter-spacing:.12em}
.sect-head .sp{font-family:var(--mono);font-size:10px;letter-spacing:.3em;color:var(--stone);text-transform:uppercase}

/* grid */
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:26px;padding-bottom:44px}

/* card */
.card{--tc:#CE9F6E;position:relative;aspect-ratio:5/7;background:#0e0e10;border-radius:6px;
  box-shadow:0 20px 40px rgba(0,0,0,.45), 0 2px 0 rgba(255,255,255,.04) inset;
  transition:transform .25s ease}
.card:hover{transform:translateY(-6px)}
.frame{position:absolute;inset:0;border:1px solid rgba(206,159,110,.4);border-radius:6px;
  display:flex;flex-direction:column;padding:11px 11px 9px;gap:6px;
  background:linear-gradient(180deg, rgba(255,255,255,.035), rgba(0,0,0,.12));}
.frame::after{content:"";position:absolute;inset:4px;border:1px solid rgba(246,242,234,.07);border-radius:4px;pointer-events:none}

.r-common .frame{border-color:rgba(140,134,126,.5)}
.r-rare .frame{border-color:rgba(206,159,110,.65)}
.r-ultra .frame{border-color:rgba(206,159,110,.9);box-shadow:0 0 26px rgba(206,159,110,.16) inset}
.r-legend .frame{border-color:#CE9F6E;box-shadow:0 0 34px rgba(206,159,110,.24) inset}
.r-secret{background:var(--bone);color:var(--noir)}
.r-secret .frame{border-color:var(--noir)}
.r-secret .frame::after{border-color:rgba(20,20,22,.15)}
.r-secret .art{border-color:var(--noir)!important;background:#efe9dd}
.r-secret .base, .r-secret .weak, .r-secret .fit p, .r-secret .ability p{color:#3b3b3e}
.r-secret .hwb{color:var(--rust)!important}

/* card header */
.head{display:flex;justify-content:space-between;align-items:baseline;gap:8px}
.name{font-family:var(--serif);font-size:16px;letter-spacing:.06em;line-height:1.1}
.spirit{font-family:var(--mono);font-size:8px;letter-spacing:.14em;color:var(--stone);white-space:nowrap}
.spirit b{font-size:15px;color:var(--bone);letter-spacing:0}
.r-secret .spirit b{color:var(--noir)}
.subhead{display:flex;justify-content:space-between;align-items:baseline;gap:6px}
.epithet{font-family:var(--edit);font-style:italic;font-size:11.5px;color:var(--sand)}
.r-secret .epithet{color:var(--espresso)}
.tchip{font-family:var(--mono);font-size:7px;letter-spacing:.12em;color:var(--tc);
  border:1px solid color-mix(in srgb, var(--tc) 45%, transparent);padding:2px 5px;white-space:nowrap}

/* art */
.art{position:relative;flex:1;min-height:0;border:1px solid color-mix(in srgb, var(--tc) 40%, rgba(246,242,234,.12));
  background:radial-gradient(120% 90% at 50% 30%, color-mix(in srgb, var(--tc) 15%, transparent), transparent 62%), #0a0a0c;
  overflow:hidden}
.sigil{position:absolute;inset:0;display:grid;place-items:center}
.sigil svg{width:86%;height:86%}
.ghost{position:absolute;right:6px;bottom:-14px;font-family:var(--serif);font-size:78px;line-height:1;
  color:var(--tc);opacity:.14;pointer-events:none}
.artmeta{position:absolute;left:7px;top:6px;right:7px;display:flex;justify-content:space-between;
  font-family:var(--mono);font-size:6.5px;letter-spacing:.2em;color:var(--stone)}

/* holo */
.holo .art::after{content:"";position:absolute;inset:0;pointer-events:none;
  background:conic-gradient(from 210deg, #CE9F6E, #F6F2EA, #63809A, #A3472E, #CE9F6E);
  mix-blend-mode:color-dodge;opacity:.10}
.r-legend.holo .art::after{opacity:.16}

/* text blocks */
.fit h4,.ability h4{font-family:var(--mono);font-size:7.5px;letter-spacing:.22em;color:var(--stone);
  text-transform:uppercase;margin-bottom:2px}
.ability h4 b{color:var(--gilt);font-weight:500}
.fit p,.ability p{font-size:9.5px;line-height:1.42;color:#d8d3c9}
.ability p{color:#a8a399}
.weak{font-family:var(--mono);font-size:6.5px;letter-spacing:.14em;color:var(--stone);
  border-top:1px solid rgba(246,242,234,.1);padding-top:4px}

/* stats */
.stats{display:grid;grid-template-columns:1fr 1fr;gap:2px 12px}
.stats div{display:flex;align-items:center;gap:5px;font-family:var(--mono);font-size:7px;color:var(--stone);letter-spacing:.1em}
.stats b{color:var(--bone);font-size:8.5px;min-width:17px;text-align:right;letter-spacing:0}
.r-secret .stats b{color:var(--noir)}
.bar{flex:1;height:3px;background:rgba(246,242,234,.12);position:relative;overflow:hidden}
.bar i{position:absolute;inset:0 auto 0 0;background:var(--tc)}

/* base */
.base{display:flex;justify-content:space-between;font-family:var(--mono);font-size:6px;
  letter-spacing:.12em;color:var(--stone);text-transform:uppercase}
.base .hwb{color:var(--gilt)}

/* back + pack showcase */
.showcase{display:grid;grid-template-columns:1fr 1fr;gap:40px;padding:70px 0;border-bottom:1px solid rgba(246,242,234,.1)}
.showcase h3{font-family:var(--serif);font-weight:400;font-size:26px;margin-bottom:14px}
.showcase p{font-size:12px;color:#c9c4bb;max-width:52ch;margin-bottom:14px}
.backcard{aspect-ratio:5/7;max-width:320px;background:var(--noir);border:1px solid var(--gilt);
  display:grid;place-items:center;position:relative}
.backcard svg{width:64%;opacity:.9}
.backcard .bb{position:absolute;bottom:12px;font-family:var(--mono);font-size:7px;letter-spacing:.3em;color:var(--stone)}
.pack{max-width:320px;aspect-ratio:6/10;border:1px solid var(--gilt);
  background:linear-gradient(160deg,#1b1a1d,#0c0c0e 60%);display:flex;flex-direction:column;
  align-items:center;justify-content:space-between;padding:26px 22px;text-align:center}
.pack svg{width:44px}
.pack .pk{font-family:var(--mono);font-size:7px;letter-spacing:.3em;color:var(--gilt);text-transform:uppercase}
.pack h4{font-family:var(--serif);font-weight:400;font-size:24px;letter-spacing:.14em;line-height:1.1}
.pack .pk2{font-family:var(--mono);font-size:6.5px;letter-spacing:.22em;color:var(--stone);text-transform:uppercase}

/* checklist */
.check{padding:70px 0}
.check h2{font-family:var(--serif);font-weight:400;font-size:34px;margin-bottom:26px;letter-spacing:.06em}
.check table{width:100%;border-collapse:collapse;font-size:11px}
.check th{font-family:var(--mono);font-size:8px;letter-spacing:.2em;text-transform:uppercase;color:var(--stone);
  text-align:left;padding:8px 10px;border-bottom:1px solid rgba(246,242,234,.25)}
.check td{padding:7px 10px;border-bottom:1px solid rgba(246,242,234,.08);font-family:var(--mono);font-size:9px;letter-spacing:.06em}
.check td.nm{font-family:var(--serif);font-size:13px;letter-spacing:.05em}
.check td .sym{color:var(--gilt);margin-right:6px}
.check td.tp{color:var(--stone)}

footer.foot{padding:60px 0 90px;text-align:center;font-family:var(--mono);font-size:9px;
  letter-spacing:.3em;color:var(--stone);text-transform:uppercase}

@media (max-width:1200px){ .grid{grid-template-columns:repeat(3,1fr)} }
@media (max-width:900px){
  .grid{grid-template-columns:repeat(2,1fr)} .intro{grid-template-columns:1fr} .showcase{grid-template-columns:1fr}
  .intro > div{border-right:0;border-bottom:1px solid rgba(246,242,234,.12)}
}
@media (max-width:560px){ .grid{grid-template-columns:1fr} }

@media print{
  @page{size:A4;margin:7mm}
  body{background:#fff;color:#000}
  header.mast,.intro,.sect-head,.showcase,.check,footer.foot{display:none}
  .sect{border:0;padding:0}
  .grid{display:block;padding:0}
  .card{width:63.5mm;height:88.9mm;aspect-ratio:auto;display:inline-block;margin:1mm;
    box-shadow:none;transform:none!important}
}
"""


def page_html():
    by_type = {t: [c for c in CH if c[4] == t] for t in TYPE_ORDER}
    sections = []
    for t in TYPE_ORDER:
        info = TYPES[t]
        cards = "".join(card_html(c) for c in by_type[t])
        sections.append(f"""
<section class="sect" id="type-{t.lower()}">
  <div class="sect-head">
    <span class="num">{info['numeral']}</span>
    <h2>{t}</h2>
    <span class="sp">{info['sport']} · {len(by_type[t])} CARDS</span>
  </div>
  <div class="grid">{cards}</div>
</section>""")

    rows = []
    for c in CH:
        r = RARITY[c[5]]
        rows.append(f"<tr><td>#{c[0]:02d}</td><td class=\"nm\">{c[1]}</td><td class=\"tp\">{c[4]} · {c[3]}</td>"
                    f"<td><span class=\"sym\">{r['sym']}</span>{r['label']}</td><td>{c[10]}</td></tr>")
    checklist = "".join(rows)

    n_rar = {k: sum(1 for c in CH if c[5] == k) for k in RARITY}
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>VALOR · Fashion Superhumans · Series One</title>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&family=IBM+Plex+Mono:wght@400;500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<div class="wrap">

<header class="mast">
  <div class="k">VALOR presents</div>
  <h1>FASHION SUPERHUMANS</h1>
  <div class="sub">Series One · The Forty · A collectible study in sport, style and spirit</div>
  <div class="meta">
    <span>40 Cards</span><span>8 Types</span><span>5 Rarities</span><span>EPH 6:10-18</span><span>S.D.G.</span>
  </div>
</header>

<div class="intro">
  <div>
    <div class="k">The set</div>
    <h3>Forty champions. One book.</h3>
    <p>Forty superhumans of sport and style, each wearing a look from the house wardrobe and carrying a hidden word only the owner can read. Series One spans eight types, from VOLT on the track to SHADE on the street.</p>
  </div>
  <div>
    <div class="k">How to read</div>
    <ul>
      <li><b>SPIRIT</b>Overall power, averaged from four stats.</li>
      <li><b>PWR/SPD/STY/FTH</b>Power, speed, style, faith.</li>
      <li><b>ABILITY</b>What the champion does in play.</li>
      <li><b>HIDDEN WORD</b>Look it up. That's the point.</li>
    </ul>
  </div>
  <div>
    <div class="k">Rarities</div>
    <ul>
      <li><b>● COMMON</b>{n_rar['common']} cards</li>
      <li><b>◆ RARE</b>{n_rar['rare']} cards</li>
      <li><b>★ ULTRA</b>{n_rar['ultra']} cards · holo</li>
      <li><b>✦ LEGEND</b>{n_rar['legend']} cards · holo</li>
      <li><b>✠ SECRET</b>{n_rar['secret']} card · #40</li>
    </ul>
  </div>
</div>

{"".join(sections)}

<section class="showcase">
  <div>
    <h3>The back</h3>
    <p>Every card reverses to the house back: noir, gilt frame, the sword-cross at center and the motto below. Same back for all forty - the front is the identity.</p>
    <div class="backcard">
      <svg viewBox="0 0 100 140" fill="#CE9F6E"><path d="M50 2l5 7-5 7-5-7z"/><path d="M46 16h8v21h-8z"/><path d="M16 37h68v7H16z"/><path d="M46 44h8v68l-4 21-4-21z"/></svg>
      <div class="bb">VALOR · SOLI DEO GLORIA · S1</div>
    </div>
  </div>
  <div>
    <h3>The pack</h3>
    <p>Booster wrapper: five cards plus one guaranteed holo. Printed on foil noir, sealed with a gilt band. Full-size artwork in <span style="font-family:var(--mono);font-size:10px">booster-pack.svg</span>.</p>
    <div class="pack">
      <div class="pk">VALOR</div>
      <svg viewBox="0 0 100 140" fill="#CE9F6E"><path d="M50 2l5 7-5 7-5-7z"/><path d="M46 16h8v21h-8z"/><path d="M16 37h68v7H16z"/><path d="M46 44h8v68l-4 21-4-21z"/></svg>
      <div>
        <h4>FASHION<br>SUPERHUMANS</h4>
        <div class="pk2" style="margin-top:8px">SERIES ONE · 5 CARDS + 1 HOLO</div>
      </div>
      <div class="pk">S.D.G.</div>
    </div>
  </div>
</section>

<section class="check">
  <h2>Set checklist</h2>
  <table>
    <tr><th>#</th><th>Champion</th><th>Sport</th><th>Rarity</th><th>Hidden word</th></tr>
    {checklist}
  </table>
</section>

<footer class="foot">VALOR · Fashion Superhumans · Series One · Soli Deo Gloria</footer>
</div>
</body>
</html>
"""


def main():
    open(os.path.join(HERE, "cards.html"), "w").write(page_html())
    data = [{
        "num": c[0], "name": c[1], "epithet": c[2], "sport": c[3], "type": c[4],
        "rarity": c[5],
        "stats": dict(zip(("pwr", "spd", "sty", "fth"), c[6])),
        "spirit": spirit(c), "fit": c[7], "ability": c[8], "abilityText": c[9],
        "hiddenWord": c[10],
        "weakness": WEAK[c[4]][0], "resist": WEAK[c[4]][1],
    } for c in CH]
    open(os.path.join(HERE, "cards.json"), "w").write(json.dumps(data, indent=2, ensure_ascii=False))
    prints()
    checklist()
    print("wrote cards.html, cards.json, card-back.svg, booster-pack.svg, set-checklist.md")


# ------------------------------------------------------------ print pieces
def wordmark_path():
    """Outlined VALOR wordmark from the brand pack, if it's nearby."""
    import re
    src = os.path.join(HERE, "..", "valor-brand-pack", "02-identity", "logo-wordmark.svg")
    if not os.path.exists(src):
        return None, None, None
    s = open(src).read()
    d = re.search(r'<path fill="[^"]*" d="([^"]+)"', s).group(1)
    vb = re.search(r'viewBox="([^"]+)"', s).group(1).split()
    return d, float(vb[2]), float(vb[3])


def wordmark(width, x, y, fill):
    d, w, h = wordmark_path()
    if d is None:
        return f'<text x="{x}" y="{y + width * 0.22}" font-family="Didot,Georgia,serif" font-size="{width * 0.3}" letter-spacing="{width * 0.02}" fill="{fill}">VALOR</text>'
    s = width / w
    return (f'<g transform="translate({x:.2f} {y:.2f}) scale({s:.5f})">'
            f'<path fill="{fill}" d="{d}"/></g>')


def prints():
    BONE, NOIR, GILT, STONE, SAND = "#F6F2EA", "#141416", "#CE9F6E", "#8C867E", "#D6C8B5"
    # ---- card back 500x700
    b = [f'<rect width="500" height="700" fill="{NOIR}"/>',
         f'<rect x="16" y="16" width="468" height="668" fill="none" stroke="{GILT}" stroke-width="1.4"/>',
         f'<rect x="24" y="24" width="452" height="652" fill="none" stroke="{GILT}" stroke-opacity=".35" stroke-width=".7"/>']
    # corner crosses
    for cx, cy in ((44, 44), (456, 44), (44, 656), (456, 656)):
        b.append(f'<g transform="translate({cx - 8} {cy - 12}) scale(0.16)" fill="{GILT}">'
                 '<path d="M50 2l5 7-5 7-5-7z"/><path d="M46 16h8v21h-8z"/>'
                 '<path d="M16 37h68v7H16z"/><path d="M46 44h8v68l-4 21-4-21z"/></g>')
    b += [f'<circle cx="250" cy="300" r="150" fill="none" stroke="{GILT}" stroke-opacity=".25" stroke-dasharray="2 6"/>',
          f'<circle cx="250" cy="300" r="118" fill="none" stroke="{GILT}" stroke-opacity=".18"/>',
          f'<g transform="translate(196 200) scale(1.08)" fill="{GILT}">'
          '<path d="M50 2l5 7-5 7-5-7z"/><path d="M46 16h8v21h-8z"/>'
          '<path d="M16 37h68v7H16z"/><path d="M46 44h8v68l-4 21-4-21z"/></g>',
          wordmark(190, 155, 388, BONE),
          f'<text x="250" y="452" text-anchor="middle" font-family="Helvetica,Arial,sans-serif" font-size="9" letter-spacing="4" fill="{SAND}">CHRISTIAN STREET LUXURY</text>',
          f'<text x="250" y="612" text-anchor="middle" font-family="Menlo,monospace" font-size="8" letter-spacing="3.4" fill="{STONE}">FASHION SUPERHUMANS · SERIES ONE</text>',
          f'<text x="250" y="640" text-anchor="middle" font-family="Menlo,monospace" font-size="8" letter-spacing="3.4" fill="{GILT}">SOLI DEO GLORIA</text>',
          f'<text x="250" y="668" text-anchor="middle" font-family="Menlo,monospace" font-size="7" letter-spacing="2" fill="{STONE}">S.D.G. · VAL-40 · MMXXVI</text>']
    open(os.path.join(HERE, "card-back.svg"), "w").write(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 700" width="500" height="700">\n'
        + "\n".join(b) + "\n</svg>\n")

    # ---- booster pack 600x1000
    p = [f'''<defs>
  <linearGradient id="foil" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#1d1c20"/><stop offset=".45" stop-color="#0e0e10"/>
    <stop offset=".75" stop-color="#1a181b"/><stop offset="1" stop-color="#0b0b0d"/>
  </linearGradient>
  <radialGradient id="glow" cx=".5" cy=".34" r=".5">
    <stop offset="0" stop-color="#CE9F6E" stop-opacity=".22"/><stop offset="1" stop-color="#CE9F6E" stop-opacity="0"/>
  </radialGradient>
</defs>''',
         '<rect width="600" height="1000" fill="url(#foil)"/>',
         '<rect width="600" height="1000" fill="url(#glow)"/>',
         f'<rect x="18" y="18" width="564" height="964" fill="none" stroke="{GILT}" stroke-width="1.6"/>',
         f'<rect x="26" y="26" width="548" height="948" fill="none" stroke="{GILT}" stroke-opacity=".3" stroke-width=".8"/>',
         wordmark(180, 210, 66, BONE),
         f'<text x="300" y="150" text-anchor="middle" font-family="Menlo,monospace" font-size="10" letter-spacing="6" fill="{STONE}">CHRISTIAN STREET LUXURY</text>',
         f'<g transform="translate(246 210) scale(1.08)" fill="{GILT}">'
         '<path d="M50 2l5 7-5 7-5-7z"/><path d="M46 16h8v21h-8z"/>'
         '<path d="M16 37h68v7H16z"/><path d="M46 44h8v68l-4 21-4-21z"/></g>',
         f'<text x="300" y="410" text-anchor="middle" font-family="Didot,\'Bodoni 72\',Georgia,serif" font-size="44" letter-spacing="10" fill="{BONE}">FASHION</text>',
         f'<text x="300" y="460" text-anchor="middle" font-family="Didot,\'Bodoni 72\',Georgia,serif" font-size="44" letter-spacing="4" fill="{BONE}">SUPERHUMANS</text>',
         f'<text x="300" y="500" text-anchor="middle" font-family="Menlo,monospace" font-size="11" letter-spacing="6" fill="{GILT}">SERIES ONE · THE FORTY</text>',
         f'<line x1="120" y1="530" x2="480" y2="530" stroke="{GILT}" stroke-opacity=".4"/>',
         f'<text x="300" y="565" text-anchor="middle" font-family="Menlo,monospace" font-size="10" letter-spacing="4" fill="{SAND}">5 CARDS + 1 HOLO GUARANTEED</text>']
    # barcode
    rnd = random.Random(40)
    x = 220
    bars = []
    while x < 380:
        w = rnd.choice([2, 3, 5])
        bars.append(f'<rect x="{x}" y="700" width="{w}" height="46" fill="{BONE}"/>')
        x += w + rnd.choice([2, 3, 4])
    p += [f'<g opacity=".85">{"".join(bars)}</g>',
          f'<text x="300" y="762" text-anchor="middle" font-family="Menlo,monospace" font-size="8" letter-spacing="3" fill="{STONE}">VAL-S1-40 · 6 00040 00040 7</text>',
          f'<circle cx="300" cy="830" r="34" fill="none" stroke="{GILT}" stroke-width="1"/>',
          f'<text x="300" y="826" text-anchor="middle" font-family="Menlo,monospace" font-size="8" letter-spacing="2" fill="{GILT}">18+</text>',
          f'<text x="300" y="838" text-anchor="middle" font-family="Menlo,monospace" font-size="5" letter-spacing="1" fill="{STONE}">COLLECT</text>',
          f'<text x="300" y="906" text-anchor="middle" font-family="Menlo,monospace" font-size="8" letter-spacing="3.6" fill="{STONE}">NAMED FOR THE ARMOR · EPH 6:10-18</text>',
          f'<text x="300" y="936" text-anchor="middle" font-family="Menlo,monospace" font-size="9" letter-spacing="4" fill="{GILT}">SOLI DEO GLORIA</text>',
          f'<text x="300" y="960" text-anchor="middle" font-family="Menlo,monospace" font-size="7" letter-spacing="2.6" fill="{STONE}">VALOR · DRESS COURAGE</text>']
    open(os.path.join(HERE, "booster-pack.svg"), "w").write(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 1000" width="600" height="1000">\n'
        + "\n".join(p) + "\n</svg>\n")


def checklist():
    lines = ["# VALOR · FASHION SUPERHUMANS · Series One", "",
             "## Set checklist · 40 cards", "",
             "| # | Champion | Type | Sport | Rarity | Hidden word |",
             "|---|---|---|---|---|---|"]
    for c in CH:
        r = RARITY[c[5]]
        lines.append(f"| {c[0]:02d} | {c[1]} | {c[4]} | {c[3]} | {r['sym']} {r['label']} | {c[10]} |")
    n = {k: sum(1 for c in CH if c[5] == k) for k in RARITY}
    lines += ["", "## Distribution", "",
              f"- ● COMMON - {n['common']}",
              f"- ◆ RARE - {n['rare']}",
              f"- ★ ULTRA (holo) - {n['ultra']}",
              f"- ✦ LEGEND (holo) - {n['legend']}",
              f"- ✠ SECRET - {n['secret']}",
              "", "## Files", "",
              "- `cards.html` - the full set, readable in any browser, printable",
              "- `cards.json` - structured card data",
              "- `card-back.svg` - the shared card back",
              "- `booster-pack.svg` - foil booster wrapper",
              "- `generate_cards.py` - regenerates everything",
              "", "_Soli Deo Gloria._"]
    open(os.path.join(HERE, "set-checklist.md"), "w").write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
