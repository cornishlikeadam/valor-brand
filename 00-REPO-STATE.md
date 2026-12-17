# VALOR · Repo state vs. the transfer pack and the newer companion

Checked on disk 2026-12-17. Counts are real file counts.

## What this repo is

`cornishlikeadam/valor-brand` holds **one commit**, "VALOR brand kit v0.1" (2026-12-17 02:56 ET), with **12 files**:

| Path | What |
|---|---|
| `README.md` | Working-folder index + guardrails ("Drafts only") |
| `BRAND.md` | Brand book v0.1: Halo Arch logo, cream/ink/oxblood/gold/sage palette, voice, claim rules, scripture policy |
| `COMMERCE.md` | Assortment, unit economics, suppliers, storefront, labels |
| `COMMUNITY.md` | Channels, 30-day calendar, referral, partners, press kit "to assemble" (§8) |
| `CLEARANCE.md` | Name/domain notes |
| `APPROVED_SCRIPTURE.md` | Approved-verse register (none approved yet) |
| `LAUNCH_CHECKLIST.md` | Status + next actions |
| `tokens.css` | Design tokens |
| `assets/valor-mark.svg`, `assets/valor-logo-primary.svg`, `assets/valor-logo-stacked.svg` | Halo Arch mark + two lockups |
| `catalog/valor-air-catalog.pdf` | VALOR AIR seatback catalog, 45 pages, US Letter. Byte-identical to the catalog PDF attached to the chat. |

## Which edition it reflects

**Neither.** It is an earlier, separate brand-kit draft:

- **Not the transfer pack edition** (2027 Relaunch package). None of the transfer folders are here: no `04-STATE/`, no `05-DELIVERABLE-CURRENT/` (the 11-page package), no `06-BRAND-PACK/`, `07-SUPERHUMANS/`, `08-SEASON2-NIGHT-SHIFT/`, `09-SEASON1-UGC/`, and none of the five transfer `.md` files.
- **Not the newer "Alternate Edition Companion"** either. None of its "made" items are here: no Night Shift Vol. II 12 plates, no 8 campaign heroes, no Ep.1 trailer, no 78 s Ep.2 film, no 12-page dossier.

It also uses a different identity from the transfer pack:

| | This repo (brand kit v0.1) | Transfer pack / companion |
|---|---|---|
| Mark | Halo Arch: cathedral arch, V inside, star at apex | "a cross that is also a sword" |
| Palette | ink `#1c1917`, cream `#fbf7ee`, oxblood `#7d1a25`, gold `#b08d3c`, sage `#5c6656`, plaster `#e7dfd2` | bone `#F6F2EA`, noir `#141416`, espresso, sand, stone, rust, indigo, gilt |
| Lines | VALOR + "Dress courage." is not used; tagline "Wear the painting." | VALOR house ("Dress courage.", Soli Deo Gloria, Joshua 1:9) + VALOR MY HEAD media line |
| Scripture | KJV allowed; approved list empty | Joshua 1:9 as anchor verse |

The new work in this PR follows **this repo's** identity (Halo Arch, tokens.css palette, "Wear the painting."), because that is what the repo defines.

## Missing compared with `01-WHAT-WE-HAVE.md`

| Transfer-pack asset | In repo? |
|---|---|
| Brand pack `valor-brand-pack/` (42 files): strategy, logo system, brand book, hangtag/labels, line sheet, GTM docs, landing mock, lookbook HTML, legal checklist | No. Only 3 draft logo SVGs and the brand book text above. |
| 2027 Relaunch package (99 files, 11 pages + bundled assets) | No |
| Season 1 UGC library (305 files): 40 originals, 40 9:16 + 40 4:5 crops, shot list, scripts, content board, hero-8 prompts | No |
| Season 2 Night Shift (160 files): 12 looks + crops, Ep.1 refs, cards, films | No |
| Fashion Superhumans (7 files) | No |
| `gen-log.json` spend ledger | No |
| Video, 4K stills, full-res refs | No (the manifest excluded these on purpose anyway) |

Some of the catalog's 72 embedded images are usable stand-ins, and this PR extracts 20 of them (see below).

## What that means for the G0 list

| G0 / roadmap item | Possible here? |
|---|---|
| Print lookbook PDF (P1 #7; companion weeks 2–6 "export of Section III") | Partly. There is no lookbook HTML or Section III, so this PR builds a print lookbook from the catalog frames instead. |
| Card deck print file (companion weeks 2–6) | No. The Superhumans card source (`cards.html`, `cards.json`) is not in the repo. |
| Press + social kit (P1 #10) | Yes, from the repo SVGs + catalog frames. Done. |
| Email/SMS flows (P1 #11) | Yes, from COMMUNITY.md / COMMERCE.md. Done as drafts. |
| Contact sheet / asset index refresh | Yes. Done for what is here. |
| G1 hero test | On hold: see `generation/01-g1-hero-test-hold.md`. |
