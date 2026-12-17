# G1 · Season 1 hero test: prepared, ON HOLD

**Status: do not fire.** Nothing here has been generated. Spend on this branch: **$0.00**.
Budget per the transfer pack: $10.00 cap, $4.065 spent, **$5.935 left** (not re-verified here, because `gen-log.json` is not in this repo).

## Why it is on hold

The two planning documents disagree about whether the 8 heroes exist:

| Source | Says |
|---|---|
| Transfer pack `01-WHAT-WE-HAVE.md` (C) and `02-WHAT-TO-BUILD.md` (P0 #2) | "Hero 8 generated stills: NOT made." Prompts written in `PROMPTS-8-hero-ugc.md`. |
| `03-MASS-GENERATION-QUEUE.md` | G1 = Season 1 hero 8, 8 stills, Gemini 3 Pro Image, ~$0.24, gated on one test still. |
| Newer "What to Build Next" (Alternate Edition Companion, Dec 2026) | "**8 campaign hero images: made.**" Next spend rank 1 is "12 new stills + 8 heroes (~$0.64)", i.e. a new batch, not the original 8. |

And this repo holds neither the prompts nor the images: there is no `PROMPTS-8-hero-ugc.md`, no Season 1 UGC crops, no `gen-log.json`.
If the newer companion is current, the original G1 test would pay again for work that is done.

**Owner decision needed:** which is true?
1. The 8 heroes are made → skip G1. The next paid item is the companion's rank 1 (12 new stills + 8 heroes, ~$0.64), which still needs one test first.
2. The 8 heroes are not made → approve the single test below (~$0.03).

## The test, ready if option 2 is confirmed

- **Model / route:** Gemini 3 Pro Image, 1K, 9:16. Listed rate **$0.03 per call** (queue doc; companion lists $0.03 for 1K/2K social stills). One call only.
- **Balance after:** $5.935 − $0.03 = **$5.905**.
- **Reference:** attach the matching supplied Season 1 fit as the GARMENT reference only (copy shape, print and VALOR placement; ignore the person, background and lighting). Those references are not in this repo, so they have to come from the Mac working copy or be uploaded by the owner.
- **Log:** add the call to `gen-log.json` with call_id, model, resolution, reserved/actual cost, status, file, QA verdict.
- **Output name:** `01-<slug>.jpg` in a new folder. Never overwrite an approved asset.
- **Prompt provenance:** the original hero-8 prompts are not in this repo. The draft below follows the queue doc's still pattern and catalog Scene 01. Once `PROMPTS-8-hero-ugc.md` is available, use hero #1 from that file instead.

### Draft prompt (hero 01, Lion in the Square)

```
Photorealistic vertical 9:16 smartphone photo with light 35mm film grain and slightly lifted blacks, one real light source: late-afternoon golden hour.

A young man stands in a Savannah, Georgia square beside a weathered stone lion statue. He wears the cream oversized VALOR hoodie from the garment reference: the Renaissance Madonna and Child painting printed large across the chest, small VALOR wordmark at the hem, ribbed cuffs. Black knotted durag, loose black trousers, a maroon backpack strap over one shoulder, hands in pockets.

One impossible thing only: a thin, softly glowing gold halo floats above his head, like a painted saint's halo. Everything else is boringly real: live oaks, iron fence, tourists blurred in the background who do not notice the halo.

He is deadpan and mid-task, weight shifted to one leg, chin level, shoulders relaxed. Phone-photo honesty, not studio polish.

Use the reference for the garment only: copy its shape, print and VALOR placement; ignore the reference person, background and lighting.

No other logos, no readable text besides VALOR, no watermark, no CGI look, no plastic skin, correct hands with five fingers.
```

### Acceptance criteria (QA the one test before any batch)

1. Exactly one impossible thing (the halo), and it reads as a halo, not a lamp or lens flare.
2. The garment matches the reference: cream oversized hoodie, Madonna and Child print intact and unmelted, VALOR at the hem, legible.
3. Wearer is deadpan; background people ignore the halo.
4. Hands, face and fabric look real: five fingers, no plastic skin, no CGI sheen.
5. No other logos, stray text or watermark. 9:16.
6. Does not duplicate another Season 1 concept.
7. The face is clearly synthetic or not identifiable, and is never presented as a real shoot or a customer.
8. Call logged in `gen-log.json` with actual cost ≤ $0.05.

Pass = all 8. Then ask the owner before the remaining 7 (~$0.21).
