# Red-team approval gate — expert panel scorecards (internal review, honest)
Panel = adversarial internal reviewers simulating each lens. Scores are **our review grades**, not external endorsements. Gate: every lens ≥7/10 after fixes, or the package does not claim “red-team approved.”

| Lens | Question they attack | Evidence in package | Known weak points (pre-loaded fixes) | Score target |
|---|---|---|---|---|
| Investor | Why now, why you, what breaks first? | S1 film proof, Ep.1 trailer, drop economics, 90-day calendar | No traction/sales data invented; COGS unquoted → quote gate + waitlist threshold stated | ≥7 |
| Luxury/street buyer | Would this rack next to Fear of God/Rhude? | Night Shift looks, magazine lookbook, fabric specs | Synthetic samples only → human shoot + fit samples are Phase 2, labelled | ≥7 |
| Customer (Believer in City) | Price? Size? Does it mock my faith? | Built Different core kept ($50–95) + premium capsule; reverent scripture-reference system | Stale BF hero fixed in upgrade mock; size capture in waitlist | ≥7 |
| Film/TV producer | Does Ep.1 read as series or demo? | 4 refs, 12-scene trailer structure, dialogue hero scene | Text-to-video consistency limits → 2-take picks, refs, honest “trailer” label | ≥7 |
| Theologian reviewer | Hermeneutics responsible or meme theology? | Ps 13 / Job / Jn 9 / Rom 8 spine, “takes” framing, viewer-reading prompt | Ep.1 is trailer, not full episode; full script needs reviewer pass before Series Ep.1 full | ≥7 (trailer) |
| Legal/IP | Whose art, whose marks? | Original-art guardrail (PDF 01), no Rick/Morty likenesses, no other-brand logos in frame | VMH/VALOR trademark search + kendren.us verification are pre-launch gates, listed | ≥7 with gates |
| Creative director (Off-White lens) | Lookbook energy without copying? | Industrial captions, LOOK numbering, sword-cross zip-tag translation, margin credits | Layout inspiration only; no trademarked motifs copied | ≥7 |

## Fix log (living, updated as QA lands)
- Stills QA: diner/record/flower impossible cues subtle in still → video motion + captions carry; flagged in shot list, not hidden.
- Site audit: stale Black Friday preorder hero, truncated “Built Di” nav, GoDaddy preview leak → all in client-site-audit.md with fixes.
- Pricing tension: live $50 core vs luxury pack → resolved as core+premium architecture (see audit).
- Test 01 cap patch mark (tiny third-party-like logo on cap) → noted; lookbook crop avoids cap detail where possible.
- Video test/episode QA: appended when clips land (face/hands/text failures → retake reserve).
Approval statement allowed only when all lenses ≥7 with gates explicitly listed as next-phase, never as already-done.
