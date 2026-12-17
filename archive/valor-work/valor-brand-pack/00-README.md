# VALOR
## Brand Pack · Edition One

**Christian street luxury · Dress Courage.**

This pack is the complete starter system for VALOR - a Christian street-luxury fashion house - from the first strategic thought to the hangtag on the garment. Everything here is editable source: SVG marks, HTML documents, Markdown strategy.

---

## What's inside

| Folder | Contents | Open first |
|---|---|---|
| `01-strategy/` | Brand strategy, positioning, audience, voice, naming & taglines | `brand-strategy.md` |
| `02-identity/` | Logo system (SVG), color tokens, typography, **the brand book** | `brand-book.html` |
| `03-assets/` | Hangtag, woven label, care label, sticker, mailer, dust bag, scripture paper, social templates | `hangtag.svg`, `social/` |
| `04-collection/` | Chapter I line sheet, tech pack template, size charts, sourcing checklist | `collection-one-line-sheet.md` |
| `05-gtm/` | 90-day launch plan, pricing & financial model, press release, Instagram kit, investor one-pager | `launch-plan-90-days.md` |
| `06-website/` | E-commerce landing page mock | `index.html` |
| `07-lookbook/` | Lookbook & art direction, with the source moodboard | `lookbook.html` |
| `08-legal-starter/` | Trademark, entity and ops checklist | `trademark-and-ops-checklist.md` |

## The brand in ten lines

- **Name:** VALOR - Latin for courage and worth.
- **Category:** Christian street luxury.
- **Tagline:** _Dress courage._
- **Motto:** _Soli Deo Gloria_ (`S.D.G.`)
- **Anchor verse:** "Be strong and courageous." - Joshua 1:9
- **Mark:** a cross that is also a sword.
- **Wordmark:** Didot, outlined, tracked wide.
- **Palette:** Bone `#F6F2EA` · Noir `#141416` · Espresso `#4F3E32` · Sand `#D6C8B5` · Stone `#8C867E` · Rust `#A3472E` · Indigo `#63809A` · Gilt `#CE9F6E`
- **Signature detail:** the hidden word - a verse reference only the wearer sees.
- **Chapter I:** The Whole Armor (Ephesians 6:10-18), 12 styles, $65-$1,200.

## Why this pack is a $25,000 deliverable

| Workstream | Value |
|---|---|
| Strategy, positioning, audience, naming | $3,000 |
| Visual identity: logo system, color, typography | $6,000 |
| Brand book: rules, specimens, guidance | $4,000 |
| Product direction + Chapter I line sheet | $3,000 |
| Tech pack template, size chart, sourcing system | $3,000 |
| Go-to-market, pricing model, launch plan | $4,000 |
| Website, lookbook, social kit, merch assets | $2,000 |
| **Total** | **$25,000** |

## How to use it

1. Read `01-strategy/brand-strategy.md` first - every other decision points back to it.
2. Open `02-identity/brand-book.html` in a browser (print to PDF from there for a client copy).
3. Replace placeholders (`[city]`, `[handle]`, `[partner]`) before sharing.
4. Regenerate logo and merch assets after edits:
   `python3 02-identity/_src/generate_logos.py`
   `python3 03-assets/_src/generate_merch.py`

## Asset notes

- All marks are **outlined SVG** - no font file required to use the logo.
- Live text uses free stand-ins (Playfair Display / Cormorant Garamond / Inter / IBM Plex Mono) with system fallbacks (Didot / Bodoni / Baskerville / Helvetica). License a Didot-class face before commercial web use if you want the exact wordmark feel in text.
- Colors were extracted from the supplied 156-image moodboard (`07-lookbook/moodboard/`).

_Soli Deo Gloria._
