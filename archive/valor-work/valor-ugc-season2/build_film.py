#!/usr/bin/env python3
"""Build Ep.1 trailer cards + assemble film with ffmpeg. Local-only, $0."""
import os, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont

R = "/Users/kjcornish/valor-work/valor-ugc-season2"
VID = f"{R}/07-ep1-video"
CARD = f"{R}/07-ep1-cards"
OUT = f"{R}/08-film"
W, H = 1080, 1920
BONE = (246, 242, 234)
GILT = (206, 159, 110)
NOIR = (20, 20, 22)
STONE = (140, 134, 126)

FONT_CANDIDATES_SERIF = ["/System/Library/Fonts/Supplemental/Bodoni 72.ttc",
                        "/System/Library/Fonts/Supplemental/Didot.ttc",
                        "/System/Library/Fonts/Supplemental/Georgia.ttf",
                        "/System/Library/Fonts/Supplemental/Times New Roman.ttf"]
FONT_CANDIDATES_MONO = ["/System/Library/Fonts/Menlo.ttc",
                       "/System/Library/Fonts/Supplemental/Courier New.ttf"]

def font(kind, size):
    for p in (FONT_CANDIDATES_SERIF if kind == "serif" else FONT_CANDIDATES_MONO):
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                continue
    return ImageFont.load_default()

def card(path, kicker=None, title=None, sub=None, small=None):
    im = Image.new("RGB", (W, H), NOIR)
    d = ImageDraw.Draw(im)
    # thin gilt frame
    m = 56
    d.rectangle([m, m, W - m, H - m], outline=GILT, width=2)
    y = H // 2
    items = []
    if kicker: items.append(("mono", kicker, GILT, 30))
    if title: items.append(("serif", title, BONE, 96))
    if sub: items.append(("serif", sub, BONE, 52))
    if small: items.append(("mono", small, STONE, 26))
    # measure
    blocks = []
    for kind, text, color, size in items:
        f = font(kind, size)
        wrapped = textwrap.fill(text, width=22 if size >= 90 else 30)
        bbox = d.multiline_textbbox((0, 0), wrapped, font=f, align="center")
        blocks.append((wrapped, f, color, bbox, size))
    total = sum(b[3][3] - b[3][1] for b in blocks) + 34 * (len(blocks) - 1)
    y = (H - total) // 2
    for wrapped, f, color, bbox, size in blocks:
        tw = bbox[2] - bbox[0]
        d.multiline_text(((W - tw) // 2, y), wrapped, font=f, fill=color, align="center")
        y += (bbox[3] - bbox[1]) + 34
    im.save(path, quality=90)

def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)

def main():
    os.makedirs(CARD, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    cards = {
        "c0-open":   dict(kicker="VALOR MY HEAD", title="Episode One", small="SAVANNAH · GEORGIA"),
        "c1-ps13":   dict(kicker="A QUESTION TO THE QUIET", title="How long, Lord?", small="PSALM 13:1"),
        "c2-job":    dict(kicker="THE OLD COMPLAINT", title="I cry to You, and You do not answer.", small="JOB 30:20"),
        "c3-jn9":    dict(kicker="A BORN QUESTION", title="Who sinned?", small="JOHN 9:2"),
        "c4-rom8":   dict(kicker="THE WHOLE CREATION", title="Groans for the children.", small="ROMANS 8:22"),
        "c5-rev21":  dict(kicker="THE END OF THE ANSWER", title="And He will wipe every tear.", small="REVELATION 21:4"),
        "c6-title":  dict(kicker="VALOR MY HEAD · SEASON TWO", title="THE HALO WON'T TURN OFF", small="EPISODE ONE · THE QUESTION BOOK"),
        "c7-next":   dict(kicker="NEXT", title="Why does the light stay on?", small="EP.2 · THE PRACTICE FIELD"),
        "t0-open":   dict(kicker="VALOR MY HEAD", title="Night Shift", small="SAVANNAH, AFTER DARK"),
        "t1-end":    dict(kicker="THE 2027 RELAUNCH", title="Dress Courage.", small="VALOR APPAREL CO. · S.D.G."),
    }
    for name, kw in cards.items():
        card(f"{CARD}/{name}.jpg", **kw)

    # ---------- trailer ----------
    # scene order: (source, start, len, mute?) ; cards between acts
    scenes = [
        (f"{CARD}/c0-open.jpg", None, 3.0, True),
        (f"{VID}/ep1-s01-practice-halo-test.mp4", 0.3, 4.6, True) if os.path.exists(f"{VID}/ep1-s01-practice-halo-test.mp4") else (f"{R}/07-ep1-video-test/S1-practice-halo-test.mp4", 0.3, 4.6, True),
        (f"{VID}/ep1-s02-t1.mp4", 0.3, 4.6, True),
        (f"{VID}/ep1-s02-t2.mp4", 0.3, 4.6, True),
        (f"{CARD}/c1-ps13.jpg", None, 2.6, True),
        (f"{VID}/ep1-s03-t2.mp4", 0.3, 4.6, True),
        (f"{VID}/ep1-s04-t3.mp4", 0.3, 4.6, True),
        (f"{CARD}/c2-job.jpg", None, 2.6, True),
        (f"{VID}/ep1-s05-t1.mp4", 0.3, 4.6, True),
        (f"{VID}/ep1-s06-t3.mp4", 0.3, 4.6, True),
        (f"{CARD}/c3-jn9.jpg", None, 2.6, True),
        (f"{VID}/ep1-s07-t2.mp4", 0.3, 4.6, True),
        (f"{CARD}/c4-rom8.jpg", None, 2.6, True),
        (f"{VID}/ep1-s08-veo.mp4", 0.0, 8.0, False),
        (f"{VID}/ep1-s09-t2.mp4", 0.3, 4.6, True),
        (f"{VID}/ep1-s10-t2.mp4", 0.3, 4.6, True),
        (f"{CARD}/c5-rev21.jpg", None, 3.0, True),
        (f"{VID}/ep1-s05-t2.mp4", 0.3, 4.6, True),
        (f"{CARD}/c6-title.jpg", None, 4.0, True),
        (f"{CARD}/c7-next.jpg", None, 3.0, True),
    ]
    missing = [s[0] for s in scenes if not os.path.exists(s[0])]
    if missing:
        print("MISSING (skipped):")
        for m in missing: print("  ", m)
    scenes = [s for s in scenes if os.path.exists(s[0])]

    with open(f"{OUT}/concat.txt", "w") as fh:
        for i, (src, ss, dur, mute) in enumerate(scenes):
            seg = f"{OUT}/seg-{i:02d}.mp4"
            if src.endswith(".jpg"):
                cmd = ["ffmpeg", "-y", "-v", "error", "-loop", "1", "-t", f"{dur}", "-i", src,
                       "-vf", f"scale={W}:{H},format=yuv420p,fps=24", "-an",
                       "-c:v", "libx264", "-preset", "medium", "-crf", "18", seg]
            else:
                # center-crop to 9:16 then scale
                vf = f"crop=min(iw\\,ih*9/16):ih,scale={W}:{H},format=yuv420p,fps=24"
                cmd = ["ffmpeg", "-y", "-v", "error", "-ss", f"{ss}", "-t", f"{dur}", "-i", src,
                       "-vf", vf]
                if mute:
                    cmd += ["-an"]
                else:
                    cmd += ["-c:a", "aac", "-b:a", "128k"]
                cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "18", seg]
            run(cmd)
            fh.write(f"file '{seg}'\n")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{OUT}/concat.txt",
         "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "aac",
         "-pix_fmt", "yuv420p", f"{R}/VALOR-Ep1-trailer.mp4"])
    print("trailer done")

    # ---------- real-lane teaser ----------
    teaser = [
        (f"{CARD}/t0-open.jpg", None, 3.0, True),
        (f"{VID}/real-t3-dock-bell.mp4", 0.3, 4.6, True),
        (f"{VID}/real-t2-locker-steam.mp4", 0.3, 4.6, True),
        (f"{CARD}/t1-end.jpg", None, 4.0, True),
    ]
    teaser = [s for s in teaser if os.path.exists(s[0])]
    with open(f"{OUT}/teaser-concat.txt", "w") as fh:
        for i, (src, ss, dur, mute) in enumerate(teaser):
            seg = f"{OUT}/tseg-{i:02d}.mp4"
            if src.endswith(".jpg"):
                cmd = ["ffmpeg", "-y", "-v", "error", "-loop", "1", "-t", f"{dur}", "-i", src,
                       "-vf", f"scale={W}:{H},format=yuv420p,fps=24", "-an",
                       "-c:v", "libx264", "-preset", "medium", "-crf", "18", seg]
            else:
                vf = f"crop=min(iw\\,ih*9/16):ih,scale={W}:{H},format=yuv420p,fps=24"
                cmd = ["ffmpeg", "-y", "-v", "error", "-ss", f"{ss}", "-t", f"{dur}", "-i", src,
                       "-vf", vf, "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "18", seg]
            run(cmd)
            fh.write(f"file '{seg}'\n")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{OUT}/teaser-concat.txt",
         "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
         f"{R}/VALOR-NightShift-real-teaser.mp4"])
    print("teaser done")

if __name__ == "__main__":
    main()
