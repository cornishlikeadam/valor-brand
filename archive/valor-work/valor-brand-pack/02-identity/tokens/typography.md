# Typography
_VALOR house type system_

## 1. The three voices

| Voice | License | Licensed alternative (shop use) | Where |
|---|---|---|---|
| **Display serif** | Didot (system serif, for the wordmark outlines) | **Playfair Display**, **Bodoni Moda**, or a custom cut | Wordmark, headlines, product names |
| **Editorial serif** | - | **Cormorant Garamond** | Scripture lines, lookbook, About |
| **Body sans** | - | **Inter** or Helvetica Now | Everything else |
| **Technical mono** | - | **IBM Plex Mono** | Verse refs, SKUs, size, labels |

> Didot is a system font used to *draw the logo outlines* (the SVGs are already outlined, so no font file is needed to use them). For live text, license a Didot-class face or use Playfair Display as the free stand-in.

## 2. Scale (web / deck)

| Token | Size | Line | Use |
|---|---|---|---|
| step-5 | 80px | 0.95 | Editorial headlines |
| step-4 | 56px | 1.0 | Section titles |
| step-3 | 40px | 1.05 | Page titles |
| step-2 | 28px | 1.15 | H2 / product names |
| step-1 | 20px | 1.25 | H3 / lead |
| step-0 | 15px | 1.55 | Body |
| step--1 | 12px | 1.5 | Caption, label |

## 3. Rules

1. **All caps + wide tracking** (`0.12-0.32em`) for the wordmark, labels, and slogans. Never all-caps for paragraphs.
2. **Scripture in italic editorial serif**, reference in mono, always `BOOK CH 1:2` format (e.g. `EPH 6:11`).
3. Product names in display serif caps: `THE JOSHUA HOODIE`.
4. Never stretch, outline, gradient, or shadow the wordmark.
5. Minimum website body 15px; minimum label 10px at print 300dpi.

## 4. Pairing example

> **Dress courage.**
> _Be strong and courageous. Do not be afraid..._
> `JOSHUA 1:9`

Display line 1 (Didot/Playfair caps, widest tracking), editorial line 2 (Cormorant italic), mono line 3 (small caps, stone color).
