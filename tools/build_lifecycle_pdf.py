#!/usr/bin/env python3
"""Export lifecycle/01-flow-map.html to PDF (headless Chrome, local, $0)."""
import os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = os.path.join(ROOT, "lifecycle", "01-flow-map.html")
subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                "--print-to-pdf=" + src[:-5] + ".pdf", "file://" + src], check=True,
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print("wrote lifecycle/01-flow-map.pdf")
