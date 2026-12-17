#!/usr/bin/env python3
"""Export press-kit HTML pages to PDF with headless Chrome (local, $0)."""
import os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for rel in ["press-kit/03-press/01-press-one-pager.html"]:
    src = os.path.join(ROOT, rel)
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    "--print-to-pdf=" + src[:-5] + ".pdf", "file://" + src], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("wrote", rel[:-5] + ".pdf")
