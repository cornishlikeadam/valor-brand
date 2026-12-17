# VALOR — Commerce & Product Plan (v0.1)

Draft. Prices and costs are planning numbers, not quotes. No supplier is contacted and no
order is placed without the owner. Name clearance (Phase 0) comes before any label.

## 1. Launch assortment (hero 3 + supporting)

| # | Product | Materials / construction (to confirm with supplier) | Sizes | MOQ | Landed cost target | MSRP | Launch qty |
|---|---|---|---|---|---|---|---|
| 1 | Madonna Hoodie | 400–420 gsm brushed fleece, 80/20 cotton/poly, screen or DTG chest print, ribbed cuffs | XS–3XL | 100 | $30 | $98 | 150 |
| 2 | Lion & Angels Relief Puffer | Padded shell, 3D embossed/embroidered chest panel, full zip, lining | XS–2XL | 50 | $95 | $248 | 60 |
| 3 | Painting Socks | Combed cotton blend, full-print knit, crew cuff | OS | 300 | $5 | $18 | 300 |
| 4 | Cherub Balaclava | Rib knit, allover print, one size | OS | 150 | $11 | $38 | 150 |
| 5 | NOT2L8 Tote | 12 oz canvas, screen print, woven handles | OS | 200 | $7 | $24 | 200 |
| 6 | Compass-Star Shirt | Poplin or heavy tee, embroidered compass + chest hit | S–3XL | 100 | $14 | $76 | 120 |
| 7 | Cathedral Phone Case | TPU shell, UV-print arch scene | Model-specific | 100 | $12 | $44 | 100 |
| 8 | Renaissance Journal | A5, 120 gsm paper, linen cover, foil mark | OS | 250 | $9 | $32 | 250 |

Launch with 1–3 hero pieces in stock and the rest made-to-order or pre-order. Never
buy all eight at once.

## 2. Unit economics

Formulas
- Payment fee = `2.9% × price + $0.30` (Stripe / Shopify standard)
- Gross margin $ = `price − landed cost − payment fee`
- Gross margin % = `margin $ ÷ price`
- Breakeven units = `fixed launch costs ÷ margin $`

| Product | MSRP | Landed | Fee | Margin $ | Margin % | Breakeven units* |
|---|---|---|---|---|---|---|
| Hoodie | $98 | $30 | $3.14 | $64.86 | 66% | 54 |
| Puffer | $248 | $95 | $7.49 | $145.51 | 59% | 25 |
| Socks | $18 | $5 | $0.82 | $12.18 | 68% | 289 |
| Balaclava | $38 | $11 | $1.40 | $25.60 | 67% | 137 |
| Tote | $24 | $7 | $1.00 | $16.00 | 67% | 219 |
| Shirt | $76 | $14 | $2.50 | $59.50 | 78% | 59 |
| Phone case | $44 | $12 | $1.58 | $30.42 | 69% | 116 |
| Journal | $32 | $9 | $1.23 | $21.77 | 68% | 161 |

\* against $3,500 fixed launch costs (samples $600, photography $800, storefront + setup
$500, packaging $400, labels $200, launch marketing $500, buffer $500).

Read: the hoodie and puffer pay back fast; socks are a basket-builder, not a business.
Every product must clear 55% gross margin or it does not launch.

## 3. First-order cash (illustrative, hero-only start)

| Item | Qty | Landed | Cash |
|---|---|---|---|
| Hoodie | 150 | $30 | $4,500 |
| Puffer | 60 | $95 | $5,700 |
| Socks | 300 | $5 | $1,500 |
| Tote | 200 | $7 | $1,400 |
| Packaging + labels | — | — | $900 |
| **Total** | | | **$14,000** |

Mitigation: pre-order the puffer (highest cash, slowest sell-through), stock the hoodie
and socks. A $5,000 first run (hoodie + socks + tote) is a valid smaller start.

## 4. Supplier criteria & vetting (no outreach yet)

Shortlist sources: Maker's Row, ThomasNet, local GA/SC cut-and-sew shops, and existing
brands' "made by" labels.

Vet every supplier on
- [ ] Sample quality: stitch density, print durability (wash 3×), color match
- [ ] Capability for the 3D relief panel (puffer) vs standard knits
- [ ] MOQ, lead time, sample fee, payment terms (never 100% up front)
- [ ] Certifications (e.g., OEKO-TEX) and honest answers about labor practices
- [ ] References from two other small brands
- [ ] IP/confidentiality: artwork stays yours, no resale of the design
- [ ] Landed cost: FOB + freight + duty + insurance, quoted to your door
- [ ] QC process and defect policy

Decision rule: three quotes, one sample each from the top two, pick on sample + landed
cost + trust, not on the lowest FOB.

## 5. Storefront decision

Recommendation: **Shopify first**, custom later.

| | Shopify | Custom (Stripe + kj backend) |
|---|---|---|
| Time to launch | Days | Weeks |
| Hardware | Hosted | You own uptime, PCI scope, fraud, taxes |
| Cost | $29/mo + fees | Dev time + fees |
| Flexibility | Apps, theme | Unlimited |
| Right when | First 12 months | >500 orders/mo or deep bundle/SMS logic |

Requirements for launch storefront: products with real photos, size charts, shipping and
returns policy, tax setup, discount codes, email capture, abandoned-cart email, order
confirmation, and a test transaction before opening.

Migration triggers to custom: order volume, subscription/bundle logic, or wanting checkout
inside the SMS conversation.

## 6. Fulfillment

- Phase A: print-on-demand for the tee and tote, in-stock for hoodie/socks.
- Phase B: 3PL when >50 orders/week; inventory in one warehouse.
- Every order: tissue, sticker, hang tag, thank-you card (one sentence, handwritten when possible).

## 7. Packaging & labels checklist (legal)

- [ ] Fiber content (percentages, generic names)
- [ ] Country of origin ("Made in …")
- [ ] Manufacturer identity: company name or RN number
- [ ] Care instructions (machine wash cold, etc.)
- [ ] "Made in USA" claim only if the FTC standard is met; otherwise say the origin honestly
- [ ] California Prop 65 warning if applicable
- [ ] No faith claim may imply a guaranteed outcome
- [ ] Paper goods: country of origin on the back or the insert
- [ ] Packaging recycling claims only where true

Hang tag: mark front, `VALOR` + "wear the painting", SKU + size on the back, care icon strip.
Care label: woven, sewn into the side seam. Legal label: separate or combined if compliant.

## 8. Photography shot list

1. Product on cream, shadowless (catalog match)
2. On-model front, back, detail (three looks per hero)
3. Flat lay with props: stone, linen, one dramatic shadow
4. Packaging/unboxing
5. Lifestyle in Savannah (square, chapel, market)
6. 5–10 second video loops for ads and stories

## 9. Validation before inventory

- Pre-order or waitlist offer on the puffer before the cash order.
- 48-hour community poll between two colorways.
- Minimum demand bar per SKU before ordering: 20% of launch qty pre-sold or waitlisted.

## 10. Timeline (calendar-bound, starts after clearance)

| Week | Work |
|---|---|
| 1 | Finalize lineup + specs, supplier shortlist, request quotes |
| 2–3 | Samples, fit review, cost sheet final |
| 4 | Storefront setup, photography brief |
| 5 | Sample approval, pre-order open |
| 6 | Labels + packaging approved, final order |
| 7–10 | Production + shipping |
| 11 | Photography, product pages, test order |
| 12 | Launch drop |

## 11. Guardrails

- No deposit or purchase order without an owner-approved budget and a signed cost sheet.
- No supplier claim (living wage, eco) republished unless documented.
- One storefront, one currency, one shipping promise at launch.
- Refunds honored without argument for 30 days; the policy is written before the first sale.
