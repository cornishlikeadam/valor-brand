# MASS-GENERATION QUEUE

What to generate en masse, in what order, at what price. Verified routes from the project catalog (prices are listed rates, not quotes): **Gemini 3 Pro Image (reapi) $0.03/call at 1K** (range $0.03–$0.034), **Seedance 1 Lite 720p $0.036/s**, **Veo 3.1 Fast $0.15/s with audio**, plus cheaper still routes GPT Image 2 ($0.0064), GPT Image 2.5 ($0.005), Flux Schnell ($0.003) for anything that does not need photoreal garment fidelity.

**Budget state: $5.935 remaining of the $10.00 cap.** All batches below assume one take per asset; retakes come out of the reserve.

## Batch ladder (fits the remaining budget)

| # | Batch | Assets | Route | Est. cost | Gate before firing |
|---|---|---:|---|---:|---|
| G0 | Free/local finishing | crops, contact sheets, PDF exports, captions, shot lists, asset index | local | $0 | none |
| G1 | Season 1 hero 8 | 8 stills | Gemini 3 Pro Image | $0.24 | one test still QA'd |
| G2 | Season 2 motion | 12 × 5s clips | Seedance Lite 720p | $2.16 | one test clip QA'd |
| G3 | Superhuman portraits | 40 | Gemini 3 Pro Image | $1.20 | art-direction test ×3 |
| G4 | Chapter I product views | 12 styles × 3 views | Gemini 3 Pro Image | $1.08 | one style QA'd |
| G5 | Packaging mockups | 8 scenes | Gemini 3 Pro Image | $0.24 | one QA'd |
| G6 | Ep.1 remaining scenes | 4 × 5s | Seedance Lite | $0.72 | board locked |
|  | **Total** |  |  | **$5.64** | leaves $0.295 reserve |

Recommended order: **G1 → G2 → G6 → G5 → G3 → G4**. G1–G2 closes the UGC season; G6 closes the trailer; G3–G4 are the sellable platform assets and can be deferred if the budget must stay for retakes.

## Prompt patterns (keep the house consistent)

**Still (looks):** photorealistic vertical 9:16, smartphone/35mm film grain, lifted blacks, one real light source. Reference = garment only; copy shape/print/VALOR placement, ignore person/background/lighting. New styling with swag: weight shifted, chin level, shoulders relaxed, mid-task. One impossible thing only. No other logos or readable text, no watermark, no CGI look, no plastic skin, correct hands.

**Motion (5s):** start from the approved still; move ONLY the impossible thing + natural cloth/hair/blink; deadpan wearer; background locals ignore it; camera locked or slow push; no morphing faces, no text drift, no extra fingers.

**Product view:** studio-flat or on-form, bone seamless background, one soft key + shadow, exact garment spec from the line sheet (520gsm terry, 14oz denim, lambskin varsity), VALOR embroidery/shots legible, hidden-word placement shown in the macro view.

**Portrait (card art):** house palette, Renaissance marble/cherub/stained-glass language worn as streetwear, gilt halo as the only shine, type motif per champion, clean silhouette that survives at card size.

## Rules for every batch
1. Fire **one** test, QA it against its acceptance criteria, then batch.
2. Log every call in `gen-log.json` (call_id, model, resolution, reserved/actual, status, file, QA).
3. Stop before the cap; never exceed $0.05/call or the batch cap.
4. Hosted reference URLs expire (treg links) — re-host before a later batch.
5. Failed calls that return `task_not_found` hold no charge; retry once with the same prompt before rewriting.
6. Name files `NN-slug.jpg`; never overwrite an approved asset.

## Beyond this budget (needs a new budget line)

Estimated at the same rates; these are what "mass generating" the whole brand looks like:

| Campaign | Assets | Est. cost |
|---|---:|---:|
| Full Season 1 + Season 2 UGC motion library | 52 clips (12 S1 heroes + 40 supplied) | ~$9.36 |
| Ad creative library (3 scripts × 3 ratios × 3 audiences) | 27 | ~$0.81 |
| Lookbook spreads + social carousels | 50 | ~$1.50 |
| 4K hero upscales (12 looks) | 12 | ~$0.40 |
| Full Ep.1 (8–11 min, 100–130 clips + 4–8 Veo hero scenes) | ~110–140 | ~$30–35 |
| Season 3 (12 stills + 12 clips, new concept) | 24 | ~$2.50 |
| Superhuman holo + alt-art variants | 40 | ~$1.20 |

Full-Ep.1 math: 120 × 5s Seedance × $0.036 = $21.60 + 6 Veo hero scenes × 8s × $0.15 = $7.20 ≈ $28.80, plus retakes.

## What NOT to mass-generate
- No fake customer photos or fake testimonials.
- No invented sales dashboards or traction screenshots.
- No human model likeness without consent; generated faces only, clearly synthetic, never presented as a real shoot.
- No duplicate Season 1 concepts re-skinned as Season 2.
