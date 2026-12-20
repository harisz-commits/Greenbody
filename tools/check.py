#!/usr/bin/env python3
"""Prueft alle Artikel in content/ und die gebaute Seite in site/.

Aufruf:  python3 tools/build.py && python3 tools/check.py
Meldet am Ende "alles in Ordnung" oder listet die Fehler auf (Exit-Code 1).

Strenge Regeln (Laenge, Quellen, FAQ ...) gelten nur fuer neue Artikel ab NEU_AB.
Die aus WordPress uebernommenen Texte werden nur auf Grundlegendes geprueft.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
IMG = ROOT / "assets" / "img"
SITE = ROOT / "site"
LIVE = ROOT / "tools" / "live_urls.txt"

NEU_AB = "2026-12-01"
CATEGORIES = {"Ernährung", "Keto & Low Carb", "Fitness", "Schlaf"}
KEYS = ["title", "url", "type", "category", "date", "updated", "image", "description"]
INTERN = re.compile(r"laut recherche|keyword|\bseo\b|\bki\b|chatgpt|sprachmodell|lorem ipsum|todo|xxx", re.I)

errors = []


def err(name, msg):
    errors.append(f"{name}: {msg}")


def parse(path):
    raw = path.read_text()
    m = re.match(r"---\n(.*?)\n---\n", raw, re.S)
    if not m:
        return None, raw
    meta = dict(line.split(": ", 1) for line in m.group(1).splitlines() if ": " in line)
    return meta, raw[m.end():]


def main():
    urls = {}
    items = []
    for path in sorted(CONTENT.glob("*.html")):
        name = path.name
        meta, body = parse(path)
        if meta is None:
            err(name, "Kopf (--- ... ---) fehlt")
            continue
        items.append((name, meta, body))
        for k in KEYS:
            if not meta.get(k, "").strip():
                err(name, f"Feld '{k}' fehlt")
        if meta.get("category") not in CATEGORIES:
            err(name, f"unbekannte Rubrik '{meta.get('category')}'")
        if meta.get("type") not in ("artikel", "ratgeber"):
            err(name, f"type muss artikel oder ratgeber sein, ist '{meta.get('type')}'")
        url = meta.get("url", "")
        if not re.fullmatch(r"/([a-z0-9-]+/)+", url):
            err(name, f"url '{url}' hat nicht die Form /c/slug/")
        if url in urls:
            err(name, f"url {url} doppelt (auch in {urls[url]})")
        urls[url] = name
        for k in ("date", "updated"):
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", meta.get(k, "")):
                err(name, f"{k} ist kein Datum JJJJ-MM-TT")
        if meta.get("image") and not (IMG / meta["image"]).exists():
            err(name, f"Bild assets/img/{meta['image']} fehlt")

    known = set(urls) | {"/", "/blog/", "/impressum/", "/datenschutz/"}
    # Adressen der Live-Seite (tools/live_slugs.py), falls vorhanden
    if LIVE.exists():
        known |= {l.strip() for l in LIVE.read_text().splitlines() if l.strip()}
    for name, meta, body in items:
        for href in re.findall(r'href="(/[^"#]*)', body):
            if href.startswith("/assets/"):
                if not (ROOT / href.lstrip("/")).exists():
                    err(name, f"Datei {href} fehlt")
            elif href not in known and not href.startswith("/thema/"):
                err(name, f"interner Link {href} führt ins Leere")
        for src in re.findall(r'src="(/assets/[^"]+)"', body):
            if not (ROOT / src.lstrip("/")).exists():
                err(name, f"Bild {src} fehlt")

        if meta.get("date", "") < NEU_AB:
            continue

        # ---- strenge Regeln fuer neue Artikel
        text = re.sub(r"<[^>]+>", " ", body)
        words = len(text.split())
        if not 1100 <= words <= 2200:
            err(name, f"{words} Wörter (Ziel 1200 bis 1800)")
        if len(meta.get("title", "")) > 65:
            err(name, f"Titel hat {len(meta['title'])} Zeichen (höchstens 60)")
        d = len(meta.get("description", ""))
        if not 120 <= d <= 165:
            err(name, f"description hat {d} Zeichen (Ziel 140 bis 160)")
        if meta.get("image") != f"{path_stem(name)}.webp":
            err(name, "image soll <slug>.webp heißen")
        if "<h1" in body:
            err(name, "<h1> im Text (setzt das Layout)")
        h2 = re.findall(r"<h2([^>]*)>", body)
        ids = [m.group(1) for a in h2 if (m := re.search(r'id="([^"]+)"', a))]
        if len(ids) != len(h2):
            err(name, "<h2> ohne id")
        if len(ids) != len(set(ids)):
            err(name, "doppelte h2-id")
        if len(h2) < 5:
            err(name, f"nur {len(h2)} Abschnitte (<h2>)")
        for must in ("haeufige-fragen", "quellen"):
            if must not in ids:
                err(name, f'Abschnitt <h2 id="{must}"> fehlt')
        intern = [h for h in re.findall(r'href="(/[^"#]*)', body) if not h.startswith("/assets/")]
        if len(set(intern)) < 2:
            err(name, "weniger als 2 interne Links")
        extern = re.findall(r'href="(https?://[^"]+)"', body)
        if len(set(extern)) < 3:
            err(name, "weniger als 3 Quellen-Links")
        if "amazon." in body or "amzn.to" in body:
            err(name, "Affiliate-Link im Text")
        if re.search(r"<(script|style|img|iframe)\b|\sstyle=", body):
            err(name, "nicht erlaubtes HTML (script, style, img, iframe, Inline-Style)")
        m = INTERN.search(text)
        if m:
            err(name, f"interne Notiz im Text: '{m.group(0)}'")
        if "—" in body:
            err(name, "langer Gedankenstrich (—) im Text")

    # ---- gebaute Seite
    if not SITE.exists():
        err("site/", "nicht gebaut (python3 tools/build.py)")
    else:
        for url, name in urls.items():
            if not (SITE / url.strip("/") / "index.html").exists():
                err(name, f"gebaute Seite {url} fehlt")

    if errors:
        print("\n".join(errors))
        print(f"\n{len(errors)} Fehler")
        sys.exit(1)
    print(f"{len(items)} Artikel geprüft: alles in Ordnung")


def path_stem(name):
    return name.rsplit(".", 1)[0]


if __name__ == "__main__":
    main()
