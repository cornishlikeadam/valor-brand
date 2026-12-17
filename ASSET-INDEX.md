# VALOR · Asset index (added on branch `g0-press-kit-lookbook-lifecycle`)

All items are **drafts for owner review**, not approved. Counts verified on disk.

| Path | Files | What |
|---|---:|---|
| `00-REPO-STATE.md` | 1 | Repo inventory, which edition it reflects, gaps vs. the transfer pack |
| `lookbook/01-lookbook-print-a4.html + .pdf` | 2 | A4 print lookbook, 20 pages, A4 + 3 mm bleed, trim marks; built from the catalog frames |
| `lookbook/plates/*.jpg` | 20 | Frames extracted from catalog/valor-air-catalog.pdf (12 scenes + 8 new styles) |
| `press-kit/01-logo-png/*.png` | 54 | PNG exports of the 3 repo SVGs in 6 colourways, several widths |
| `press-kit/02-social/*.png` | 18 | Profiles, banners, highlight covers, post + story templates |
| `press-kit/02-social/src/*` | 18 | HTML sources for the social PNGs |
| `press-kit/03-press/*` | 2 | Press one-pager, HTML + A4 PDF |
| `lifecycle/01-flow-map.html + .pdf` | 2 | Email + SMS lifecycle flow map, A4 landscape |
| `lifecycle/02-sms-templates.md` | 1 | SMS copy drafts + compliance notes |
| `lifecycle/03-email-subjects.md` | 1 | Subject lines + preview text |
| `lifecycle/emails/*.html` | 6 | Email templates: welcome, weekly letter, drop, restock vote, cart reminder, post-purchase |
| `lifecycle/emails/img/*.jpg` | 3 | 4:3 crops of catalog frames for the emails |
| `contact-sheets/01-catalog-frames-contact-sheet.jpg` | 1 | Contact sheet of the 20 lookbook plates |
| `generation/01-g1-hero-test-hold.md` | 1 | G1 hero test prompt, cost and acceptance criteria; on hold |
| `tools/*.py` | 5 | Build scripts (headless Chrome + Pillow) |
| `ASSET-INDEX.md` | 1 | This index |
| **Total new files** | **136** | |

## Existing files (unchanged)

The 12 files from brand kit v0.1: README, BRAND, COMMERCE, COMMUNITY, CLEARANCE, APPROVED_SCRIPTURE, LAUNCH_CHECKLIST, tokens.css, 3 logo SVGs, and the VALOR AIR catalog PDF.

## Rebuild

```bash
python3 tools/build_logo_pngs.py
python3 tools/build_social_kit.py
python3 tools/build_lookbook.py
python3 tools/build_press_pdfs.py
python3 tools/build_lifecycle_pdf.py
```

Needs `google-chrome`, Pillow and poppler-utils. The PDFs use the fonts installed on the build box; if a font is missing, the fallback may differ.
