# VALOR MY HEAD — UGC Real Fashion Content

Phone-shot fashion first. One impossible thing. Everything else boringly real.
Built from your supplied packs + PDFs in `/Users/kjcornish/valor-work/valor-ugc/`.

## What's ready to post today (supplied — verified counts)

| Folder / file | What | Count |
|---|---|---:|
| `01-supplied-ugc-40/` | Zip A UGC fits (originals, ~1062×2004) | 40 |
| `03-crops-9x16/` | Same 40 cropped to 1080×1920 (TikTok/Reels/Stories) | 40 |
| `04-crops-4x5/` | Same 40 cropped to 1080×1350 (IG feed) | 40 |
| `_supplied_extract/zipB_design80/01-fits-40/` | Zip B editorial fits (Madonna, cherub, marble lion, stained glass, lacrosse) | 40 |
| `shot-list.csv` | Every shot: source, file, format, hook, caption, status | 88 rows |
| `scripts-hooks-captions.md` | Weekly rhythm, 20 hooks, hero captions, 14-day posting order, creator brief | 1 |
| `content-board.html` | Visual board — open in a browser | 1 |

Supplied sources extracted to `_supplied_extract/`:
- `zipA_NOT2L8_marketing80/` — 40 UGC fits + 40 cereal-box posters + index + YOUR contact sheets. Poster README warns: QR scans to `https://kendren.us` — verify that URL is live before printing.
- `zipB_design80/` — 40 fits + 40 trading cards.
- `pdf-text/pdf1.txt` (Brand Pack), `pdf2.txt` (Film Prompt Pack, 60 prompts), `pdf3.txt` (Marketing/Content Assets, 90-day system). Hooks, weekly rhythm and UGC brief in this pack are from PDF 03.

## Generated hero 8 — prompt-ready, NOT yet generated (blocked, verified)

8 new concepts (mirror GRWM Madonna, Savannah cherub street, lacrosse practice,
candlelit varsity, pop magenta lion, stained-glass back, pink dove GRWM, group sanctum)
were sent to the default image model (`muse-image-2.0`). **All 8 failed: "Invalid credential."**
0 images exist in `02-generated-ugc/` except the prompt file. No unchanged retry was made.
Verbatim prompts + reference images: `02-generated-ugc/PROMPTS-8-hero-ugc.md`.
Each hero in `content-board.html` shows the closest supplied photo and is labelled PROMPT-READY.

## WAITING ON YOU — approve paid generation? (default: do not spend)

Verified today via catalog search (no call made, $0 spent). No daily-free image tool found.

| Route | Listed price/call | 8-image estimate |
|---|---:|---:|
| Gemini 3 Pro Image (reapi) | $0.03 (range $0.03–$0.034, 99.99% works) | **~$0.24–$0.27** |
| GPT Image 2 (piapi) | $0.0064 (range $0.0064–$0.169, price varies) | ~$0.05 listed, cap needed |
| GPT Image 2.5 (reapi) | $0.005 (range $0.004–$3.21, price varies) | ~$0.04 listed, cap needed |
| Flux Schnell (replicate) | $0.003 (range $0.003–$0.012) | ~$0.02–$0.10 |

**Recommended approval:** "Generate the 8 heroes via Gemini 3 Pro Image (reapi), cap $0.50 total."
That is the only store-quality photoreal route with a tight price range. Reply with that
sentence (or a different route/cap) and the 8 prompts fire immediately — each lands in
`02-generated-ugc/`, gets 9:16 + 4:5 crops, and replaces the supplied stand-ins on the board.

## How to use

1. Post from `03-crops-9x16/` (video/Reels covers) and `04-crops-4x5/` (feed).
2. First-frame text = the hook in `shot-list.csv` / `scripts-hooks-captions.md`.
3. Caption = plain words, short lines, one question at the end (PDF 03 rule).
4. Rebuild shot-list/board after any change: `python3 build_ugc_pack.py`.
