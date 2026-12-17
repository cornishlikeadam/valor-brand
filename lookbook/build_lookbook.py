"""Build the VALOR Muse lookbook: assets.json + index.html + a compressed bundle."""
import datetime, json, os, re, subprocess, zipfile
from PIL import Image

R = os.environ.get("VALOR_REPO", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(R, "lookbook")
BUNDLE = os.path.join(OUT, "bundle")
IMG_EXT = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".svg"}
VID_EXT = {".mp4", ".mov", ".webm"}
SKIP_DIRS = {".git", "lookbook"}
MAX_THUMB = 320
THUMB_Q = 70

def iso(ts):
    return datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def category(rel):
    if rel.startswith("art/remixes"): return "Remix"
    if rel.startswith("assets/"): return "Logo"
    if rel.startswith("catalog/frames/crop"): return "Catalog crop"
    if rel.startswith("catalog/frames/up"): return "Catalog frame"
    if rel.startswith("catalog/frames/gen"): return "New look"
    if rel.startswith("source-films"): return "Source film"
    if rel.startswith("archive/"): return "Archive"
    return "Other"

def human(name):
    stem = os.path.splitext(name)[0]
    return stem.replace("-", " ").replace("_", " ").strip().title()

# Concepts for remixes, from INDEX.md
concepts = {}
idx = os.path.join(R, "art", "remixes", "INDEX.md")
if os.path.exists(idx):
    for line in open(idx):
        m = re.match(r"\|\s*(r\d+)\s*\|\s*([^|]+)\|\s*([^|]+)\|", line)
        if m:
            concepts[m.group(1).upper()] = m.group(3).strip()

assets = []
n = 0
for dp, dns, fns in os.walk(R):
    dns[:] = sorted(d for d in dns if d not in SKIP_DIRS)
    for fn in sorted(fns):
        ext = os.path.splitext(fn)[1].lower()
        if ext not in IMG_EXT | VID_EXT:
            continue
        full = os.path.join(dp, fn)
        rel = os.path.relpath(full, R)
        st = os.stat(full)
        n += 1
        item = {
            "id": f"A{n:04d}", "type": "video" if ext in VID_EXT else "image",
            "path": rel, "name": human(fn), "ext": ext, "bytes": st.st_size,
            "modified": iso(st.st_mtime), "category": category(rel),
            "collection": "/".join(rel.split("/")[:2]) if "/" in rel else "",
            "concept": concepts.get(os.path.splitext(fn)[0].upper(), ""),
            "width": None, "height": None, "thumb": None,
        }
        if ext in IMG_EXT and ext != ".svg":
            try:
                with Image.open(full) as im:
                    item["width"], item["height"] = im.size
            except Exception:
                pass
        assets.append(item)

# Products from the catalog PDF
products = []
pdf = os.path.join(R, "catalog", "valor-air-catalog.pdf")
if os.path.exists(pdf):
    txt = subprocess.run(["pdftotext", pdf, "-"], capture_output=True, text=True).stdout
    lines = [l.strip() for l in txt.splitlines()]
    prev = ""
    for i, line in enumerate(lines):
        m = re.search(r"SKU (VLR-\d+[A-Z]?)\b", line)
        if not m:
            if line: prev = line
            continue
        sku = m.group(1)
        name = prev if prev and not prev.startswith("SCENE") and "SKU" not in prev else sku
        price = ""
        for nxt in lines[i+1:i+4]:
            if not nxt: continue
            if re.match(r"^(INCLUDED|\$|NOW \$|[A-Z ]*\$)", nxt):
                price = nxt; break
            break
        products.append({"id": f"P{len(products)+1:03d}", "type": "product", "name": name,
                         "sku": sku, "price": price, "path": None, "category": "Product",
                         "collection": "VALOR AIR catalog", "concept": "",
                         "width": None, "height": None, "bytes": 0, "modified": "", "ext": "", "thumb": None})
    seen = set(); uniq = []
    for p in products:
        key = (p["sku"], p["name"])
        if key not in seen:
            seen.add(key); uniq.append(p)
    products = uniq

# Link a few products to a remix image by keyword
link = {"Hoodie": "R01", "Puffer": "R24", "Sock": "R25", "Balaclava": "R09", "Backpack": "R16",
        "Phone": "R17", "Jersey": "R21", "Tote": "R14", "Durag": "R06", "Lion": "R19"}
remix_by_key = {a["name"].split()[0].upper(): a["path"] for a in assets if a["category"] == "Remix"}
for p in products:
    for word, rid in link.items():
        if word.lower() in (p["name"] + " " + p["sku"]).lower():
            p["path"] = remix_by_key.get(rid)
            break

all_items = assets + products
cats = sorted({a["category"] for a in all_items})
counts = {c: sum(1 for a in all_items if a["category"] == c) for c in cats}
data = {"generated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "repo": "cornishlikeadam/valor-brand", "counts": counts,
        "totals": {"assets": len(assets), "products": len(products), "items": len(all_items)},
        "categories": cats, "items": all_items}
os.makedirs(OUT, exist_ok=True)
json.dump(data, open(os.path.join(OUT, "assets.json"), "w"), indent=1)
print("assets", len(assets), "products", len(products), "cats", counts)

# Thumbnails for the compressed bundle
os.makedirs(os.path.join(BUNDLE, "thumbs"), exist_ok=True)
made = 0
for a in assets:
    if a["type"] != "image" or a["ext"] == ".svg":
        continue
    src = os.path.join(R, a["path"])
    dst = os.path.join(BUNDLE, "thumbs", a["id"] + ".webp")
    try:
        with Image.open(src) as im:
            im = im.convert("RGB")
            im.thumbnail((MAX_THUMB, MAX_THUMB))
            im.save(dst, "WEBP", quality=THUMB_Q, method=4)
        a["thumb"] = "thumbs/" + a["id"] + ".webp"
        made += 1
    except Exception as exc:
        print("thumb fail", a["path"], exc)
print("thumbs", made)
json.dump(data, open(os.path.join(BUNDLE, "assets.json"), "w"), indent=1)
open(os.path.join(BUNDLE, "index.html"), "w").write(open(os.path.join(OUT, "index.html")).read())
