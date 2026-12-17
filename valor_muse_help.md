# VALOR MUSE — help

The Muse is the brand's living index: one lookbook page over every image, product and
film in this repo, with metadata, search, filters and sorting.

## What exists

| Piece | Where | What it is |
|---|---|---|
| Lookbook page | `lookbook/index.html` | Self-contained HTML/CSS/JS (no dependencies) |
| Index data | `lookbook/assets.json` | Every item: id, type, category, collection, size, dimensions, modified date, SKU/price for products, concept text for remixes |
| Compressed share version | `lookbook/valor-muse-lookbook.zip` | **5.3 MB** (under the 50 MB limit): the page + index + 646 thumbnails |
| Thumbnail bundle | `lookbook/bundle/` | The unzipped compressed version |
| Rebuilder | `lookbook/build_lookbook.py` | Regenerates the index and the bundle from the repo |

## How to view it

The page fetches `assets.json`, so it needs an HTTP server (not `file://`):

```bash
# from the repo root
python3 -m http.server 8080
# then open http://localhost:8080/lookbook/
```

Or serve it from GitHub Pages (Settings → Pages → source `main`, folder `/lookbook`).
The compressed zip is for sharing: unzip it anywhere and serve that folder the same way.

## Using the lookbook

- **Search** matches name, concept, SKU, collection, category and path.
- **Type**: All / Images / Products / Films.
- **Category chips**: Archive, Remix, Catalog crop/frame, New look, Source film, Logo, Product.
- **Sort**: name, newest, largest file, category, price.
- Click any card for the full record (dimensions, file size, modified date, path, SKU/price,
  and the concept for remixes). Arrow keys page through, Esc closes.

## Adding new work

1. Drop the files anywhere in the repo (new folders become categories if mapped in
   `build_lookbook.py`).
2. Run `python3 lookbook/build_lookbook.py` from anywhere.
3. Commit `lookbook/` changes.

## Notes

- The full lookbook references the original files (the repo is ~1 GB); the compressed
  bundle carries 320 px WebP thumbnails so it stays shareable.
- Product records are parsed from the 45-page VALOR AIR catalog PDF.
- Remix concepts come from `art/remixes/INDEX.md`.
- Nothing here sends, publishes or spends anything.
