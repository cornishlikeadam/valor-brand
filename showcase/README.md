# VALOR Showcase

An Apple-style cinematic product page for the VALOR collection, built with
**React 18 + Framer Motion 11** and no build step (ESM import map + `htm`).

## Run

```bash
# from the repo root
python3 -m http.server 8080
# open http://localhost:8080/showcase/
```

It reads `../lookbook/assets.json` for the full asset index and falls back to a small
built-in selection if the index is unavailable.

## Sections

1. **Hero** - full-viewport art, parallax, giant serif tagline, scroll hint.
2. **Statement** - the brand in two sentences.
3. **Feature reveal** - sticky, scroll-driven clip-path text reveal.
4. **Counters** - animated numbers from the asset index.
5. **Gallery** - horizontal scroll sequence over the remix collection.
6. **Film** - scroll-scrubbed source film (`../source-films/01-lion-in-the-square.mp4`).
7. **Technical specs** - icon/number grid.
8. **Variant picker** - switches piece and re-themes the page accent.
9. **Configure / CTA** - product, size, quantity, live price, reserve action.
10. **Footer** - catalog, lookbook and help links.

## Design notes

- Palette from `../tokens.css`: cream, ink, oxblood, gold.
- Only `transform` and `opacity` animate; images are lazy; sticky sections use
  `100svh`; `prefers-reduced-motion` disables all motion.
- Responsive from 360px to desktop.
