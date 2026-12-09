#!/usr/bin/env python3
"""Titelbild fuer einen Artikel ablegen: assets/img/<slug>.webp, 1600 x 900.

Aufruf:  python3 tools/bild.py <url-oder-datei> <slug>
Braucht Pillow (pip install pillow).
"""
import io
import sys
import urllib.request
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SIZE = (1600, 900)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, slug = sys.argv[1], sys.argv[2]
    if src.startswith("http"):
        req = urllib.request.Request(src, headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=60).read()
    else:
        data = Path(src).read_bytes()
    img = Image.open(io.BytesIO(data)).convert("RGB")
    img = ImageOps.fit(img, SIZE, Image.LANCZOS)
    out = ROOT / "assets" / "img" / f"{slug}.webp"
    img.save(out, "WEBP", quality=82, method=6)
    print(f"{out.relative_to(ROOT)}  {SIZE[0]}x{SIZE[1]}  {out.stat().st_size // 1024} kB")


if __name__ == "__main__":
    main()
