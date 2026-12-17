#!/usr/bin/env python3
"""VALOR 2027 - What to build next: artifact roadmap + generative tech plan (PDF)."""
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer,
                                Table, TableStyle, PageBreak, KeepTogether)

OUT = "/Users/kjcornish/VALOR-2027-NEXT-STEPS.pdf"
INK = colors.HexColor("#0B0B0F")
GOLD = colors.HexColor("#C9A24B")
BONE = colors.HexColor("#F2EEE4")
MUT = colors.HexColor("#6E6A60")
PANEL = colors.HexColor("#F6F3EC")
RUST = colors.HexColor("#B4532F")

W, H = letter
M = 0.85 * inch

def S(name, **kw):
    base = dict(fontName="Times-Roman", fontSize=10.5, leading=14.5, textColor=INK)
    base.update(kw)
    return ParagraphStyle(name, **base)

TITLE  = S("title", fontName="Times-Roman", fontSize=40, leading=42, textColor=BONE)
KICK   = S("kick", fontName="Courier", fontSize=8.5, leading=12, textColor=GOLD, spaceAfter=6)
H1     = S("h1", fontName="Times-Roman", fontSize=22, leading=25, spaceBefore=4, spaceAfter=8)
H2     = S("h2", fontName="Times-Roman", fontSize=14.5, leading=17, spaceBefore=10, spaceAfter=4)
BODY   = S("body")
SMALL  = S("small", fontSize=9, leading=12.5, textColor=MUT)
MONO   = S("mono", fontName="Courier", fontSize=8.5, leading=12)
BUL    = S("bul", leftIndent=12, bulletIndent=2)

def rule(color=GOLD, w=1.2, space=8):
    t = Table([[""]], colWidths=[W - 2 * M], rowHeights=[0.5])
    t.setStyle(TableStyle([("LINEABOVE", (0, 0), (-1, 0), w, color),
                           ("TOPPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return [t, Spacer(1, space)]

def tbl(rows, widths, header=True, fs=8.6):
    data = [[Paragraph(c, MONO if r == 0 and header else S("cell", fontSize=fs, leading=fs + 3.5)) for c in row]
            for r, row in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    style = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, colors.HexColor("#D9D2C4")),
    ]
    if header:
        style += [("BACKGROUND", (0, 0), (-1, 0), PANEL), ("LINEBELOW", (0, 0), (-1, 0), 0.8, GOLD)]
    t.setStyle(TableStyle(style))
    return t

def bullets(items):
    return [Paragraph(i, BUL, bulletText="\u2022") for i in items]

def on_page(canv, doc):
    canv.saveState()
    canv.setFont("Courier", 7)
    canv.setFillColor(MUT)
    canv.drawString(M, 0.5 * inch, "VALOR \u00b7 2027 \u00b7 WHAT TO BUILD NEXT")
    canv.drawRightString(W - M, 0.5 * inch, f"PAGE {doc.page}")
    canv.setStrokeColor(GOLD)
    canv.setLineWidth(0.6)
    canv.line(M, 0.62 * inch, W - M, 0.62 * inch)
    canv.restoreState()

def cover(canv, doc):
    canv.saveState()
    canv.setFillColor(INK)
    canv.rect(0, 0, W, H, stroke=0, fill=1)
    canv.setStrokeColor(GOLD)
    canv.setLineWidth(1.2)
    canv.rect(0.5 * inch, 0.5 * inch, W - inch, H - inch, stroke=1, fill=0)
    canv.restoreState()

def build():
    doc = BaseDocTemplate(OUT, pagesize=letter,
                          leftMargin=M, rightMargin=M, topMargin=M, bottomMargin=M)
    f = Frame(M, M, W - 2 * M, H - 2 * M, id="f")
    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[f], onPage=cover),
        PageTemplate(id="body", frames=[f], onPage=on_page),
    ])
    st = []
    # ---------- cover ----------
    st += [Spacer(1, 2.6 * inch),
           Paragraph("VALOR APPAREL CO. \u00b7 2027 RELAUNCH \u00b7 SAVANNAH, GA", KICK),
           Paragraph("WHAT TO<br/>BUILD NEXT", TITLE),
           Spacer(1, 14)]
    st += rule()
    st += [Paragraph("An artifact roadmap and a generative-tech plan for the year after this dossier: what to produce, in what order, with which models, at what price.", S("sub", fontName="Times-Roman", fontSize=13, leading=18, textColor=colors.HexColor("#CFCABD"))),
           Spacer(1, 40),
           Paragraph("ALTERNATE EDITION COMPANION \u00b7 DECEMBER 2026 \u00b7 S.D.G.", MONO)]
    st.append(PageBreak())

    # ---------- 1 ----------
    st += [Paragraph("01 \u00b7 WHERE YOU ARE", KICK),
           Paragraph("The proof exists. The product does not yet.", H1)]
    st += [Paragraph("This dossier proves three things: the world works on film (two episodes), the capsule sells as image (twelve plates), and the business has an architecture (core + premium). What it cannot prove is what only money and people can: that the garments fit, that the films convert, and that the price holds. The next phase is therefore small, specific and gated - not another package.", BODY)]
    st += [Spacer(1, 6)]
    st += [tbl([
        ["Exists (this edition)", "Status"],
        ["Night Shift Vol. II - 12 plates", "made"],
        ["8 campaign hero images", "made"],
        ["Ep.1 trailer + Ep.2 film (78s)", "made"],
        ["Dossier: 12 pages, review, gates", "made"],
        ["Human shoot, samples, inventory, channel, ads", "planned, not done"],
    ], [4.1 * inch, 1.3 * inch])]
    st += [Spacer(1, 8), Paragraph("The six open gates are the real to-do list: factory quotes, human shoot + fit samples, VALOR/VMH trademark search, kendren.us QR check, music license, external script review.", SMALL)]

    # ---------- 2 ----------
    st += [Paragraph("02 \u00b7 THE ARTIFACT ROADMAP", KICK),
           Paragraph("Ninety days, in dependency order", H1)]
    st += [tbl([
        ["When", "Artifact", "Depends on", "Order of cost"],
        ["Week 0-2", "Client review: pick the hero look and the pricing architecture; sign the site mock", "none", "$0"],
        ["Week 0-2", "Trademark search, VALOR + VMH (lawyer)", "none", "gate"],
        ["Week 0-2", "kendren.us QR target verified; waitlist form captures size", "client", "gate"],
        ["Week 2-6", "Printed lookbook PDF (export of Section III) and the card deck print file", "hero look", "print quote"],
        ["Week 2-6", "Music license for the film line; Ep.2 full script + external reviewer", "none", "gate"],
        ["Week 2-8", "Samples: proto \u2192 fit \u2192 photo for the hero six", "factory quote", "$12k dev line"],
        ["Week 4-8", "Human shoot, one Savannah day: 12 editorial twins + 20 phone frames + BTS", "samples", "$8k line"],
        ["Week 6-10", "Print: magazine (100), card deck (250), tags, labels, mailers", "shoot selects", "quote"],
        ["Week 6-10", "Site deploy: 2027 redesign live on the client domain", "client credentials", "$3k line"],
        ["Week 8-12", "Inventory buy, hero tranche only - after waitlist threshold", "waitlist", "$31k line, gated"],
        ["Week 10-12", "Channel launch on the Ep.2 premiere; ads only after landing QA", "film + site", "$15.5k line"],
    ], [0.75 * inch, 3.0 * inch, 0.95 * inch, 1.05 * inch])]
    st += [Spacer(1, 6), Paragraph("Rule: never start a row before the row above it closes. The two $0 rows are the reason the expensive rows exist.", SMALL)]

    # ---------- 3 ----------
    st += [Paragraph("03 \u00b7 GENERATIVE TECH PLAN", KICK),
           Paragraph("Which model for which artifact", H1)]
    st += [Paragraph("Verified rates from this edition's generation log (per call, USD):", BODY)]
    st += [tbl([
        ["Artifact", "Model / route", "Unit", "Rate"],
        ["Print-quality stills, refs", "Gemini 3 Pro Image (4K)", "image", "$0.033"],
        ["Social stills, UGC heroes", "Gemini 3 Pro Image (1K/2K)", "image", "$0.03"],
        ["Animation clips (5s)", "Seedance Lite 720p", "clip", "$0.18"],
        ["Animation clips (5s)", "Seedance Lite 480p", "clip", "$0.09"],
        ["Dialogue hero scene (8s)", "Veo 3.1 Fast with audio", "scene", "$1.20"],
        ["Dialogue hero, no audio", "Veo 3.1 Fast, 8s", "scene", "$0.80"],
        ["Edit, cards, captions, cuts", "ffmpeg locally", "film", "$0"],
    ], [2.1 * inch, 2.2 * inch, 0.55 * inch, 0.75 * inch])]
    st += [Spacer(1, 10), Paragraph("Planned cost of a full episode (8 minutes, at scale):", H2)]
    st += [tbl([
        ["Line", "Math", "Cost"],
        ["Animation", "480s finished \u00d7 1.4 raw \u2248 134 clips \u00d7 $0.18", "~$24.1"],
        ["Dialogue heroes", "4 scenes \u00d7 8s \u00d7 $0.15", "~$4.8"],
        ["Stills and refs", "12 images \u00d7 $0.033", "~$0.4"],
        ["Edit, music", "local + license", "license only"],
        ["Total per episode", "", "~$29.3"],
    ], [2.0 * inch, 2.6 * inch, 0.95 * inch])]
    st += [Spacer(1, 4), Paragraph("A trailer (80s) costs ~$3.4: 12 clips + one Veo hero. Shorts are free cut-downs. Ad variants are free recuts of finished footage, or $0.18 per new 5s clip.", SMALL)]

    # ---------- 4 ----------
    st += [Paragraph("04 \u00b7 WHERE THE NEXT $1,000 OF GENERATION GOES", KICK),
           Paragraph("Priority order, not a wish list", H1)]
    st += [tbl([
        ["Rank", "Spend", "Why it first"],
        ["1", "12 new stills + 8 heroes (~$0.64)", "Keeps the lookbook and social engine fed at almost no cost."],
        ["2", "Ep.3 trailer (~$3.4)", "The channel needs a third proof that the series continues."],
        ["3", "Ep.3 full episode (~$29)", "Only after a reviewer signs the script and the music is licensed."],
        ["4", "Human shoot day ($4-8k, not generation)", "The one thing AI cannot prove: fit on a body."],
        ["reserve", "20% retake reserve", "Never spend the last fifth on first takes."],
    ], [0.6 * inch, 2.1 * inch, 2.8 * inch])]

    # ---------- 5 ----------
    st += [Paragraph("05 \u00b7 RULES THAT SAVED MONEY IN THIS EDITION", KICK),
           Paragraph("Keep them", H1)]
    st += bullets([
        "Log every call by call ID in a generation log; reconcile against the cap before the next batch.",
        "Never retry a failed generation unchanged - rewrite the prompt, then retry once.",
        "Check the catalog price and the input schema before firing; the same endpoint can have many channels and rates.",
        "Use image-to-video with a character reference for consistency; text-to-video only for B-roll.",
        "4K for anything that prints, 1K for anything that only scrolls.",
        "Two takes per scene maximum; the third take is a rewrite, not a reroll.",
        "Edit locally (ffmpeg). Never pay for what a script does.",
        "A failed submission that returns task_not_found holds no reservation - verifiable in the log, costs nothing.",
        "Waitlist before inventory. Quotes before margins. Samples before the shoot.",
    ])
    st += [Spacer(1, 8), Paragraph("06 \u00b7 WHAT NOT TO DO NEXT", KICK),
           Paragraph("The expensive mistakes", H1)]
    st += bullets([
        "Don't produce a third full dossier before the client has reviewed the first two.",
        "Don't commission a print run before kendren.us resolves.",
        "Don't buy inventory on a forecast - only on a waitlist threshold.",
        "Don't sell a full episode as done when what exists is a trailer; the reviewer gate is not optional.",
        "Don't let a sub-10 generation budget hide the real line items - the shoot, samples and inventory are the product.",
    ])
    st += [Spacer(1, 18)]
    st += rule()
    st += [Paragraph("VALOR \u00b7 2027 \u00b7 DRESS COURAGE \u00b7 S.D.G. \u00b7 SAVANNAH, GA", MONO)]

    doc.build(st)

if __name__ == "__main__":
    build()
    print("wrote", OUT)
