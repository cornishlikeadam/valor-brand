# WHAT TO BUILD

Asset gaps, prioritized. Every item below is something that does **not** exist yet (verified). P0 = blocks the package from "looking finished"; P1 = makes it sellable; P2 = scale.

## P0 — Close the open loops already paid for or promised

### 1. Season 2 UGC motion set (12 clips)
- **Have:** 12 Season 2 stills + crops.
- **Missing:** motion for each look. Only a handful of 5s clips exist inside the Ep.1 trailer/teaser edit.
- **Build:** 12 × 5s Seedance Lite 720p clips from each still (one impossible thing moves, wearer deadpan), then 9:16/4:5 covers and captions.
- **Acceptance:** impossible thing clearly moves; VALOR legible; faces/hands clean; no Season 1 duplication; each clip logged in gen-log.

### 2. Season 1 hero 8 generated stills
- **Have:** 8 written prompts + reference images (`valor-ugc/02-generated-ugc/PROMPTS-8-hero-ugc.md`).
- **Missing:** all 8 images, crops, board update.
- **Build:** 8 × Gemini 3 Pro Image 9:16, then crops + shot-list/board rebuild (`build_ugc_pack.py`).
- **Acceptance:** matches the supplied-stand-in intent on the content board; VALOR placement correct; no melted print.

### 3. Ep.1 full episode
- **Have:** 82.2s trailer (20 scenes/cards), 15 clips, 4 refs, concept + 12-episode slate logic, hero Veo dialogue scene with audio.
- **Missing:** full 8–11 min episode: remaining scenes, script, voices, music, sound design, final mix, YouTube packaging.
- **Build:** finish the scene board from `ep1-concept.md`, generate remaining clips, add score/SFX, cut full ep, then Shorts cut-downs.
- **Acceptance:** reads as an episode, not a demo; theologian-reviewer pass before release.

### 4. External red-team sign-off
- **Have:** internal scorecard with 7 lenses and a fix log (`redteam-scorecard.md`), scores target ≥7.
- **Missing:** actual external expert reviews/signatures. The package must not claim "red-team approved" until this exists.
- **Build:** recruit one reviewer per lens (investor, luxury buyer, customer, producer, theologian, legal/IP, creative director), send the package + scorecard, collect written verdicts, log fixes, then publish the approval page as approved.

## P1 — Make the package look finished and sellable

### 5. Chapter I product image set (12 styles)
- **Missing:** any product-ready imagery. The line sheet is text + specs.
- **Build:** per style: on-model editorial, flat-lay, detail macro (embroidery/print/hidden word), packaging shot = 4 views × 12 styles = 48 images.

### 6. Packaging & collateral photoreal mockups (8 scenes)
Hangtag, woven label, care label, sticker, mailer box, dust bag, scripture paper, tissue/box-open moment. SVGs exist; no renders.

### 7. Magazine lookbook print PDF
- **Have:** lookbook HTML (web board).
- **Missing:** print-ready PDF (A4), 4:5 social spreads, cover.
- **Build:** export from HTML with print CSS, check bleeds, add credits page.

### 8. Real website
- **Have:** `homepage-mock.html` + brand-pack landing mock; the live site (thevalorapparel.com) is the "2026 Relaunch" version and has known issues (stale Black Friday hero, truncated nav, GoDaddy preview leak per `client-site-audit.md`).
- **Build:** production Shopify (or equivalent) build: homepage, product pages, waitlist with size/color capture, About, journal, legal pages, mobile QA, SEO.

### 9. Fashion Superhumans character art
- **Have:** procedural sigil art, card frames, checklist, generator.
- **Missing:** 40 illustrated champion portraits, holo/foil variants, booster pack art.
- **Build:** 40 portraits in house style, then regenerate cards with art, print-ready sheets.

### 10. Press + social kit
Logo PNG set, founder bio, press one-pager, high-res stills, profile picture/banner/highlight covers, 3 reusable post templates per platform.

### 11. Email/SMS flows + waitlist assets
Welcome, drop announcement, restock vote, cart abandon, post-purchase. Copy partly exists in GTM docs; no flow map or templates.

## P2 — Scale and physical

### 12. Human shoot · samples · inventory · channel launch · ads
Plans are costed in `07-execution-plans.html` and `production-plans.md`; nothing executed. This is the funded next phase, not a generation job.

### 13. Ad creative library
3 proven scripts exist; build 9:16/4:5/1:1 cuts per script × 3 audiences = 27 assets once the S2 motion set lands.

### 14. Music/sound identity
No original score or sonic logo exists. Ep.1 audio is only the Veo hero line.

### 15. Wholesale line sheet with images + investor data room
Line sheet exists text-only; data room needs the package + external approvals + cap table + financial model export (XLSX/CSV).

---

## Priority order (one line)
**Finish motion + S1 heroes (paid, small) → external red team → lookbook PDF + press kit (free) → product/packaging render set → website build → superhuman art → full Ep.1 → physical phase.**
