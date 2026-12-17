# VALOR — Community & Growth Playbook (v0.1)

Draft. No account is created, no message is sent, and no list is purchased without the owner.

## 1. Objective

Launch to a warm room, not a cold internet: an owned list of people who already want it, a
small credible social presence, and a short list of partners who can carry the brand.

Targets for launch month (adjust once we have a baseline)
- 500 waitlist signups (email), 150 with SMS consent
- 2,000–5,000 followers on one primary channel, not spread thin
- 10 partner conversations, 3 stockists or collabs
- First drop: 60–80% sell-through

## 2. Channels (own what you can)

| Channel | Purpose | Owned? | Status |
|---|---|---|---|
| SMS list (kj gateway) | Drop-day alerts, restock, VIP | Yes | Gateway exists; needs drop-alert template + consent flow |
| Email list (ESP TBD) | Weekly letter, launch, receipts | Yes | Not set up |
| Instagram | Primary visual channel | Rented | Not created |
| TikTok / Reels | Reach, process videos | Rented | Not created |
| Pinterest | Evergreen catalog/mood boards | Rented | Not created |
| YouTube Shorts | Repost the reels | Rented | Not created |
| Waitlist page `/os` | Convert attention | Yes | Built (PR #7, paused) |

Handle strategy: do **not** use `@valordriven` (another company's identity). Claim
`@wearvalor` everywhere; fallbacks `@valor.savannah`, `@not2l8`, `@valorstudio`. One name
across all channels, handle reserved even if unused.

## 3. Funnel

Film / catalog / social post → `/os` waitlist (email, optional SMS consent) →
weekly email letter → drop-day SMS + email → storefront checkout (Phase 5).

Every post has exactly one CTA: join the waitlist. No "link in bio" without a bio.

## 4. Content pillars

1. **The Painting** — product, looks, the catalog, the films. (40%)
2. **The Word** — gentle faith notes, scripture in context, the story behind a piece. (25%)
3. **The Craft** — fabric, embroidery, packing, samples, the people who make it. (20%)
4. **The People** — founder, Savannah, partners, community questions. (15%)

## 5. 30-day content calendar (Day 1 = first post; dates TBD)

| Day | Pillar | Format | Hook / title | CTA |
|---|---|---|---|---|
| 1 | Painting | Reel | "Our catalog has a lion in sunglasses and we're not sorry" | Waitlist |
| 2 | Word | Carousel | "Why we make beautiful things instead of billboards" | Save |
| 3 | Craft | Photo | Embroidery close-up: the halo stitch | Waitlist |
| 4 | People | Story | Founder intro: why VALOR exists | Reply |
| 5 | Painting | Carousel | Top 5 pieces from the catalog, ranked by the lion | Waitlist |
| 6 | Word | Text | "Faith is not a slogan we print. It's the reason we bother." | Share |
| 7 | Craft | Reel | Packing the first orders (satisfying) | Waitlist |
| 8 | People | Photo | Savannah square, moss, morning light | Tag a friend |
| 9 | Painting | Reel | The puffer breathes (angel detail) | Waitlist |
| 10 | Word | Carousel | "How we choose scripture" (context, translation, care) | Save |
| 11 | Craft | Photo | Sock cuff detail: the painting wraps all the way | Waitlist |
| 12 | People | Story | Q&A sticker: "what should we make next?" | Reply |
| 13 | Painting | Photo | Phone case macro: stairs, statues, glow | Waitlist |
| 14 | Word | Text | Manifesto: "Wear the painting. Carry the standard." | Share |
| 15 | Craft | Reel | From sketch to stitch (15s) | Waitlist |
| 16 | People | Carousel | Partner spotlight (only after written permission) | Visit |
| 17 | Painting | Reel | Lookbook teaser: three looks, one song | Waitlist |
| 18 | Word | Carousel | "How to read the verse on a shirt" (context first) | Save |
| 19 | Craft | Photo | Labels, hang tags, tissue: the unboxing | Waitlist |
| 20 | People | Story | "Ask us anything" box | Reply |
| 21 | Painting | Carousel | Gift guide: under $30 / under $100 / the puffer | Waitlist |
| 22 | Word | Text | Sunday note: rest is a command, not a reward | Share |
| 23 | Craft | Reel | Sample fitting: what changed after the first sample | Waitlist |
| 24 | People | Photo | The people behind the print (with permission) | Credit |
| 25 | Painting | Reel | Drop countdown: 5 days | Waitlist |
| 26 | Word | Carousel | The veteran-owned story (only if confirmed) | Save |
| 27 | Craft | Photo | QC table: every piece checked twice | Waitlist |
| 28 | People | Story | Referral launch: "Carry the Standard" | Share |
| 29 | Painting | Reel | Drop day: the film cut | Shop |
| 30 | Word | Text | Thank you + what's next | Share |

Batch production: shoot 10 posts in one session, schedule a week at a time, keep one slot
open for reactive posts (a comment, a question, a Savannah moment).

## 6. Referral program — "Carry the Standard"

- Every waitlist member gets a code: `VALOR-<FIRSTNAME>-<4 digits>`.
- Store `referred_by` on the waitlist row and a `referral_events` table; extend the
  existing referral code in `monster/group.py` rather than inventing a second system.
- Rewards (non-cash, no spiritual framing):
  - 3 referrals → early access to the drop
  - 10 → free socks with any order
  - Top referrer of the month → $100 store credit + first look at the next collection
- Fraud guards: one entry per email + phone, no self-referral, cap 50 referrals per
  person, manual review before any reward ships.
- Message: "Bring three people who'd wear it. Get in first."

## 7. Partner pipeline (researched, not contacted)

| Partner | Type | Where | Status | Next action |
|---|---|---|---|---|
| Heavenly Books & Gifts | Church bookstore | Savannah, GA | Found via Google Maps | Draft a 2-line intro email for owner review |
| Saints & Shamrocks | Gift shop | 309 Bull St, Savannah | Found via Google Maps | Pull reviews, draft intro |
| RUF / Cru at SCAD | Campus ministries | Savannah | To identify | Find staff contacts on public pages |
| Savannah veteran orgs (VFW, Team RWB) | Veteran groups | Savannah | To map | List chapters + public emails |
| Local church gift shops | Churches | Savannah | To search | Run a places search for "church gift shop" |
| Faith blogs & podcasts | Media | Online | To research | Backlinks call (needs cap approval) |

Rules: one email per partner, written by a human, signed by the founder, with one clear ask.
No mass BCC, no scraping private addresses, no follow-up more than once.

## 8. Press kit (to assemble)

Boilerplate (50 / 100 words) · founder bio + photo · logo pack (SVG/PNG) · 5 hi-res product
images · fact sheet (launch date, price range, materials, origin) · contact + socials ·
one-line story ("Renaissance-print streetwear from Savannah").

## 9. Metrics

| Metric | Why | Target |
|---|---|---|
| Waitlist signups | Demand signal | 500 |
| SMS opt-in rate | Owned reach | 30% of signups |
| Email open / click | Message quality | 45% / 5% |
| Social saves + shares | Resonance, not vanity | 5% of reach |
| Referral conversion | Word of mouth | 20% of signups |
| Partner meetings | Distribution | 10 |
| Drop sell-through | Product-market fit | 60–80% |

## 10. Guardrails

- SMS: express written consent, quiet hours 9am–8pm local, STOP honored instantly (the
  gateway already does this), no marketing to people who only consented to transactional.
- Email: double opt-in, one-click unsubscribe, no purchased lists.
- Social: no automated DMs, no follow/unfollow bots, no reposting someone's art without credit.
- Partner messages: human review before sending; never claim a relationship that doesn't exist.
- Faith content: every verse in context, no promise of blessings, no "God told us you need this."
