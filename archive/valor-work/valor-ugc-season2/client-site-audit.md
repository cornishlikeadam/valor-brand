# Client site audit — thevalorapparel.com (fetched live, Dec 2026)
Client: **Valor Apparel Co.** (user’s client; this package upgrades their site/brand). Source: homepage fetch, canonical https://thevalorapparel.com/ (fbclid stripped).

## Verified current state
- **Platform:** GoDaddy Website Builder + GoDaddy Online Store (`/ols/...` paths, wsimg assets, “Powered by GoDaddy” footer). Preview artifact leaks “Signed in as filler@godaddy.com” in fetched markup — confirm public visitors never see account chrome; strip builder preview before launch.
- **Brand promise live:** “COURAGE-STRENGTH-AUTHORITY”, “Discover high-quality apparel at unbeatable prices”, “You weren’t created to blend in.”
- **Live collection:** BUILT DIFFERENT — Navy & Sandshell. Black Friday Exclusive: Premium Hoodies from $50, Signature Beanie $20, Winter Bundle from $65, Double Hoodie Bundle $95, code BUILT2 (save $5 on 2 hoodies). Preorder Nov 27–30, fulfillment Dec 14–18 — **stale hero**: by Dec 17 this reads expired; replace with evergreen drop/waitlist hero.
- **Nav:** Home · BUILT DIFFERENT · “Built Di” (truncated/duplicate label — fix nav naming/mobile truncation).
- **Story:** generic accessibility/inclusivity copy (“brand for everyone… unbeatable prices”) — warm but undifferentiated; no scripture, no lookbook, no media/film proof, no size/fabric proof.
- **Commerce:** Featured Products carousel (6), Shop `/olsPage=all`, newsletter 10% off signup, contact form (name/email/phone/attach files), phone 314.669.4811, copyright “Valor 2026 Relaunch”.
- **Missing for investor/customer upgrade:** lookbook, Night Shift/S2 story, Ep.1/media proof, premium tier, reviews/social proof, size guides, drop countdown/waitlist mechanics, analytics/SEO basics.

## Repositioning tension (red-team flag, must resolve in package)
Live pricing ($50 hoodie) vs invented luxury pack ($230 hoodie, $1200 leather, Portugal/Italy). **Do not erase the client’s real positioning.** Upgrade architecture:
- **Core (keep, elevate):** Built Different accessible line $50–$95 — volumes, bundles, BUILT2 mechanic retained/refreshed.
- **Premium capsule (new):** Night Shift / Chapter pieces at $95–$490 core band with lookbook treatment — margin + press layer, limited quantities.
- **Bridge language:** COURAGE·STRENGTH·AUTHORITY (client) ↔ DRESS COURAGE (brand pack) — same word, upgraded dialect. Story rewrite keeps “unbeatable prices” for core, adds craft proof (fabric weights, hidden word per garment) for premium.

## Upgrade blueprint (in package, $0 to present; build costed in production plans)
1. **Phase 1 — redesign in place (GoDaddy, days):** new hero (S2 ferry still + “Built Different. Now: Night Shift.”), evergreen drop bar, fixed nav, rewritten story, lookbook section (same HTML lookbook, embedded), Ep.1 trailer embed once produced, reviews strip placeholder (real reviews only), size guide links, newsletter→waitlist with size capture.
2. **Phase 2 — commerce upgrade (post-revenue trigger):** migrate store to Shopify (or keep GoDaddy if sales prove out) when SKU count/checkout needs exceed builder limits; preserve domain, redirects, email capture lists.
3. **Homepage mock deliverable:** `website-upgrade/homepage-mock.html` built from S2 stills — client-approval artifact, not a live deploy. Deploy requires client GoDaddy credentials/approval (not requested/held).
4. **Launch tie-in:** site relaunch timed to Ep.1 trailer premiere + Night Shift capsule waitlist (90-day calendar), ads only after landing QA (QR/UTM/waitlist form tested).

## Relaunch naming
Confirmed: this upgrade is the **2027 Relaunch** (succeeds the site’s current “Valor 2026 Relaunch” footer). All package covers, lookbook masthead and homepage mock carry “2027 RELAUNCH”.

## What this audit does NOT claim
No traffic/sales data, no backend access, no confirmation of current fulfillment status beyond copy on page. Phone/postal details as published on site.
