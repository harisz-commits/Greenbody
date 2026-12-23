#!/usr/bin/env python3
"""Prueft alle Artikel in content/ und die gebaute Seite in site/.

Aufruf:  python3 tools/build.py && python3 tools/check.py
Meldet am Ende "alles in Ordnung" oder listet die Fehler auf (Exit-Code 1).

Strenge Regeln (Laenge, Quellen, FAQ ...) gelten nur fuer neue Artikel ab NEU_AB.
Die aus WordPress uebernommenen Texte werden nur auf Grundlegendes geprueft.
"""
import re
import sys
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
IMG = ROOT / "assets" / "img"
SITE = ROOT / "site"
LIVE = ROOT / "tools" / "live_urls.txt"

NEU_AB = "2026-12-01"
CATEGORIES = {"Ernährung", "Keto & Low Carb", "Fitness", "Schlaf"}
KEYS = ["title", "url", "type", "category", "date", "updated", "image", "description"]
INTERN = re.compile(r"laut recherche|keyword|\bseo\b|\bki\b|chatgpt|sprachmodell|lorem ipsum|todo|xxx", re.I)

# Amazon-Partnerlinks, nur erlaubt bei "type: ratgeber" (siehe tools/ARTIKEL.md)
AMAZON_URL = "https://www.amazon.de/"
AMAZON_TAG = "greenbodyde-21"
AMAZON_REL = "sponsored nofollow noopener"
AMAZON_MAX = 8
AMAZON_SATZ = "Als Amazon-Partner verdiene ich an qualifizierten Verkäufen"
AMAZON_HINWEIS = "nicht selbst getestet"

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


class Links(HTMLParser):
    """Sammelt alle <a>-Tags als (Attribute, Linktext)."""

    def __init__(self, html):
        super().__init__()
        self.links = []
        self.offen = False
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.links.append([{k: v or "" for k, v in attrs}, ""])
            self.offen = True

    def handle_endtag(self, tag):
        if tag == "a":
            self.offen = False

    def handle_data(self, data):
        if self.offen:
            self.links[-1][1] += data


def host(href):
    try:
        return (urlsplit(href.strip()).hostname or "").lower()
    except ValueError:
        return ""


def is_amazon(href):
    """Amazon-Adresse (amazon.de, amazon.com, amzn.to ...), nicht z. B. aboutamazon.de."""
    return bool({"amazon", "amzn"} & set(host(href).split(".")))


def plain(html):
    """Reiner Text ohne Tags, Leerraum vereinheitlicht."""
    return " ".join(unescape(re.sub(r"<[^>]+>", " ", html)).split())


def check_amazon(name, body):
    """Regeln fuer Partnerlinks in Kaufratgebern (type: ratgeber)."""
    if "amzn.to" in body.lower():
        err(name, f"Kurzlink amzn.to ist verboten, nur {AMAZON_URL}...")
    links = [(a, " ".join(t.split())) for a, t in Links(body).links if is_amazon(a.get("href", ""))]
    if len(links) > AMAZON_MAX:
        err(name, f"{len(links)} Amazon-Links (höchstens {AMAZON_MAX})")
    for nr, (a, linktext) in enumerate(links, 1):
        href = a["href"].strip()
        if host(href) == "amzn.to":
            continue        # schon oben gemeldet
        wo = f"Amazon-Link {nr} („{linktext}“)"
        if not href.startswith(AMAZON_URL):
            err(name, f"{wo}: Adresse muss mit {AMAZON_URL} beginnen, ist '{href}'")
        tags = parse_qs(urlsplit(href).query, keep_blank_values=True).get("tag", [])
        if tags != [AMAZON_TAG]:
            ist = "fehlt" if not tags else f"ist '{', '.join(tags)}'"
            err(name, f"{wo}: Partner-ID muss genau einmal tag={AMAZON_TAG} sein, {ist}")
        if a.get("rel") != AMAZON_REL:
            err(name, f'{wo}: rel="{AMAZON_REL}" fehlt oder ist anders')
        if a.get("target") != "_blank":
            err(name, f'{wo}: target="_blank" fehlt')
        if not linktext.endswith("*"):
            err(name, f"{wo}: Linktext muss mit * enden")

    text = plain(body)
    n = text.count(AMAZON_SATZ)
    if n != 1:
        err(name, f"Pflichtsatz „{AMAZON_SATZ}“ muss genau einmal vorkommen, gefunden: {n}")
    faq = re.search(r'<h2[^>]*\bid="haeufige-fragen"', body)
    if n and faq and AMAZON_SATZ in plain(body[faq.start():]):
        err(name, 'Pflichtsatz zu Amazon muss vor <h2 id="haeufige-fragen"> stehen')
    if AMAZON_HINWEIS not in text.lower():
        err(name, f"Hinweis „{AMAZON_HINWEIS}“ fehlt")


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
        ratgeber = meta.get("type") == "ratgeber"
        if ratgeber:
            extern = [h for h in extern if not is_amazon(unescape(h))]
        if len(set(extern)) < 3:
            err(name, "weniger als 3 Quellen-Links")
        if ratgeber:
            check_amazon(name, body)
        elif "amazon." in body or "amzn.to" in body:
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
