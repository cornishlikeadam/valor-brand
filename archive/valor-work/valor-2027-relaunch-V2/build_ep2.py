#!/usr/bin/env python3
"""Cut Ep.2 'The Practice Field' - V2. Local-only ($0)."""
import os, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont

R = "/Users/kjcornish/valor-work/valor-2027-relaunch-V2"
VID = f"{R}/assets/video"
CARD = f"{R}/assets/cards"
OUT = f"{R}/assets/film"
W, H = 1080, 1920
BONE = (242, 238, 228)
GILT = (201, 162, 75)
INK = (11, 11, 15)
MUTED = (167, 162, 150)

def font(kind, size):
    cands = ["/System/Library/Fonts/Supplemental/Bodoni 72.ttc",
             "/System/Library/Fonts/Supplemental/Didot.ttc",
             "/System/Library/Fonts/Supplemental/Georgia.ttf"] if kind == "serif" else \
            ["/System/Library/Fonts/Menlo.ttc"]
    for p in cands:
        if os.path.exists(p):
            try: return ImageFont.truetype(p, size)
            except Exception: continue
    return ImageFont.load_default()

def card(path, kicker=None, title=None, small=None):
    im = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(im)
    d.rectangle([52, 52, W - 52, H - 52], outline=(58, 50, 30), width=2)
    items = []
    if kicker: items.append(("mono", kicker, GILT, 28))
    if title: items.append(("serif", title, BONE, 86))
    if small: items.append(("mono", small, MUTED, 24))
    blocks = []
    for kind, text, color, size in items:
        f = font(kind, size)
        wrapped = textwrap.fill(text, width=20 if size >= 80 else 34)
        bbox = d.multiline_textbbox((0, 0), wrapped, font=f, align="center")
        blocks.append((wrapped, f, color, bbox))
    total = sum(b[3][3] - b[3][1] for b in blocks) + 30 * (len(blocks) - 1)
    y = (H - total) // 2
    for wrapped, f, color, bbox in blocks:
        tw = bbox[2] - bbox[0]
        d.multiline_text(((W - tw) // 2, y), wrapped, font=f, fill=color, align="center")
        y += (bbox[3] - bbox[1]) + 30
    im.save(path, quality=90)

def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)

def main():
    os.makedirs(CARD, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    cards = {
        "e0": dict(kicker="VALOR MY HEAD", title="Episode Two", small="THE PRACTICE FIELD"),
        "e1": dict(kicker="THE QUESTION", title="If He already knows the end...", small="DOES MY CHOICE STILL MATTER?"),
        "e2": dict(kicker="THE POTTER&rsquo;S HOUSE", title="Can I not do with you as this potter?", small="JEREMIAH 18:1-6"),
        "e3": dict(kicker="THE OLDEST DEFENSE", title="You meant it for evil. He meant it for good.", small="GENESIS 50:20"),
        "e4": dict(kicker="THE ANSWER INSIDE THE WORKING", title="Work it out. He works in.", small="PHILIPPIANS 2:12-13"),
        "e5": dict(kicker="HELD, NOT SOLVED", title="Who are you, vessel?", small="ROMANS 9"),
        "e6": dict(kicker="VALOR MY HEAD &middot; SEASON TWO", title="THE HALO WON&rsquo;T TURN OFF", small="EPISODE TWO &middot; THE PRACTICE FIELD &middot; S.D.G."),
    }
    for n, kw in cards.items():
        card(f"{CARD}/ep2-{n}.jpg", **kw)

    scenes = [
        (f"{CARD}/ep2-e0.jpg", None, 3.0, True),
        (f"{VID}/ep2-s01-field-wide.mp4", 0.3, 4.6, True),
        (f"{VID}/ep2-s02-whiteboard.mp4", 0.3, 4.6, True),
        (f"{VID}/ep2-s03-workshop-ask.mp4", 0.3, 4.6, True),
        (f"{CARD}/ep2-e1.jpg", None, 2.8, True),
        (f"{VID}/ep2-s04-loop-hallway.mp4", 0.3, 4.6, True),
        (f"{VID}/ep2-s05-potter-wheel.mp4", 0.3, 4.6, True),
        (f"{CARD}/ep2-e2.jpg", None, 2.4, True),
        (f"{VID}/ep2-s06-outrun-loop.mp4", 0.3, 4.6, True),
        (f"{VID}/ep2-s07-genesis-assist.mp4", 0.3, 4.6, True),
        (f"{CARD}/ep2-e3.jpg", None, 2.4, True),
        (f"{VID}/ep2-s08-veo-hero.mp4", 0.0, 8.0, False),
        (f"{CARD}/ep2-e4.jpg", None, 2.4, True),
        (f"{VID}/ep2-s09-bleachers.mp4", 0.3, 4.6, True),
        (f"{VID}/ep2-s10-deliberate-drill.mp4", 0.3, 4.6, True),
        (f"{VID}/ep2-s11-potter-finished.mp4", 0.3, 4.6, True),
        (f"{CARD}/ep2-e5.jpg", None, 2.4, True),
        (f"{VID}/ep2-s12-dawn-wide.mp4", 0.3, 4.6, True),
        (f"{CARD}/ep2-e6.jpg", None, 4.0, True),
    ]
    missing = [s[0] for s in scenes if not os.path.exists(s[0])]
    if missing:
        print("MISSING:", missing)
    scenes = [s for s in scenes if os.path.exists(s[0])]

    concat = f"{OUT}/ep2-concat.txt"
    with open(concat, "w") as fh:
        for i, (src, ss, dur, mute) in enumerate(scenes):
            seg = f"{OUT}/ep2-seg-{i:02d}.mp4"
            if src.endswith(".jpg"):
                cmd = ["ffmpeg", "-y", "-v", "error", "-loop", "1", "-t", f"{dur}", "-i", src,
                       "-vf", f"scale={W}:{H},format=yuv420p,fps=24", "-an",
                       "-c:v", "libx264", "-preset", "medium", "-crf", "18", seg]
            else:
                vf = f"crop=min(iw\\,ih*9/16):ih,scale={W}:{H},format=yuv420p,fps=24"
                cmd = ["ffmpeg", "-y", "-v", "error", "-ss", f"{ss}", "-t", f"{dur}", "-i", src, "-vf", vf]
                if mute:
                    cmd += ["-an"]
                else:
                    cmd += ["-c:a", "aac", "-b:a", "128k"]
                cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "18", seg]
            run(cmd)
            fh.write(f"file '{seg}'\n")
    out = f"{R}/VALOR-Ep2-practice-field.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", concat,
         "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "aac",
         "-pix_fmt", "yuv420p", out])
    print("wrote", out)

if __name__ == "__main__":
    main()
