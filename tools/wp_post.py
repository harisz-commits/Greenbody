#!/usr/bin/env python3
"""Veröffentlicht einen Artikel aus content/ als Beitrag auf greenbody.de (WordPress).

    python3 tools/wp_post.py content/<slug>.html                # sofort veröffentlichen
    python3 tools/wp_post.py content/<slug>.html --status draft # nur als Entwurf
    python3 tools/wp_post.py content/<slug>.html --date 2026-12-10T20:30:00

Der Login kommt aus der Umgebung „Greenbody“ (dort als Netzwerk-Geheimnis für greenbody.de
hinterlegt) und wird automatisch an jede Anfrage gehängt. Im Skript steht kein Passwort.
Gibt es den Slug auf der Seite schon, wird nichts angelegt.
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

SITE = "https://greenbody.de"
API = SITE + "/wp-json/wp/v2"
CATEGORY_BLOG = 2          # Kategorie „Blog“, ergibt die Adresse /c/<slug>/
ROOT = Path(__file__).resolve().parent.parent
VOID = {"br", "img", "hr"}


def call(method, path, data=None, headers=None, raw=None):
    body = raw if raw is not None else (json.dumps(data).encode() if data is not None else None)
    h = {"Accept": "application/json", "User-Agent": "greenbody-wp-post/1.0"}
    if data is not None:
        h["Content-Type"] = "application/json"
    h.update(headers or {})
    req = urllib.request.Request(API + path, data=body, method=method, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Fehler {e.code} bei {method} {path}: {e.read().decode(errors='replace')[:400]}")


def read_article(path):
    text = Path(path).read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        sys.exit("Kein Kopf (---) in der Datei gefunden")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, m.group(2)


class TopLevel(HTMLParser):
    """Zerlegt den Text in seine obersten Elemente (p, h2, ul, table ...)."""

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.depth = 0
        self.items = []     # (tag, attrs, inneres HTML)
        self.buf = []
        self.cur = None

    def handle_starttag(self, tag, attrs):
        if self.depth == 0:
            self.cur = (tag, dict(attrs))
            self.buf = []
        else:
            self.buf.append(self.get_starttag_text())
        if tag not in VOID:
            self.depth += 1

    def handle_startendtag(self, tag, attrs):
        if self.depth:
            self.buf.append(self.get_starttag_text())

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        self.depth -= 1
        if self.depth == 0:
            self.items.append((self.cur[0], self.cur[1], "".join(self.buf)))
        else:
            self.buf.append(f"</{tag}>")

    def handle_data(self, data):
        if self.depth:
            self.buf.append(data)

    def handle_entityref(self, name):
        if self.depth:
            self.buf.append(f"&{name};")

    def handle_charref(self, name):
        if self.depth:
            self.buf.append(f"&#{name};")


def to_blocks(html):
    """Wandelt das einfache HTML aus content/ in WordPress-Blöcke um."""
    html = re.sub(r'href="/(?!/)', f'href="{SITE}/', html)
    p = TopLevel()
    p.feed(html)
    out = []
    for tag, attrs, inner in p.items:
        inner = inner.strip()
        if tag == "p":
            out.append(f"<!-- wp:paragraph -->\n<p>{inner}</p>\n<!-- /wp:paragraph -->")
        elif tag in ("h2", "h3"):
            opts = {}
            if tag == "h3":
                opts["level"] = 3
            anchor = attrs.get("id")
            idattr = ""
            if anchor:
                opts["anchor"] = anchor
                idattr = f' id="{anchor}"'
            o = " " + json.dumps(opts, ensure_ascii=False) if opts else ""
            out.append(f'<!-- wp:heading{o} -->\n<{tag} class="wp-block-heading"{idattr}>{inner}</{tag}>\n<!-- /wp:heading -->')
        elif tag in ("ul", "ol") and "<ul" not in inner and "<ol" not in inner:
            lis = re.findall(r"<li>(.*?)</li>", inner, re.S)
            items = "".join(f"<!-- wp:list-item -->\n<li>{li.strip()}</li>\n<!-- /wp:list-item -->\n\n" for li in lis).rstrip()
            o = ' {"ordered":true}' if tag == "ol" else ""
            out.append(f'<!-- wp:list{o} -->\n<{tag} class="wp-block-list">{items}</{tag}>\n<!-- /wp:list -->')
        elif tag == "table":
            out.append(f'<!-- wp:table -->\n<figure class="wp-block-table"><table>{inner}</table></figure>\n<!-- /wp:table -->')
        else:
            out.append(f"<!-- wp:html -->\n<{tag}>{inner}</{tag}>\n<!-- /wp:html -->")
    return "\n\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--status", default="publish", choices=["publish", "draft", "future"])
    ap.add_argument("--date", help="Ortszeit Wien, z. B. 2026-12-10T20:30:00 (Standard: jetzt)")
    ap.add_argument("--alt", help="Bildbeschreibung für das Titelbild (Standard: Titel)")
    ap.add_argument("--dry-run", action="store_true", help="nur umwandeln und anzeigen")
    a = ap.parse_args()

    meta, body = read_article(a.file)
    slug = Path(a.file).stem
    content = to_blocks(body)
    if a.dry_run:
        print(content)
        return

    found = call("GET", f"/posts?slug={urllib.parse.quote(slug)}&status=any&_fields=id,link,status")
    if found:
        print(f"Gibt es schon, nichts angelegt: {found[0]['link']} (ID {found[0]['id']}, {found[0]['status']})")
        return

    media_id = 0
    img = ROOT / "assets" / "img" / meta.get("image", "")
    if meta.get("image") and img.is_file():
        media = call("POST", "/media", raw=img.read_bytes(), headers={
            "Content-Type": "image/webp",
            "Content-Disposition": f'attachment; filename="{img.name}"',
        })
        media_id = media["id"]
        alt = a.alt or meta["title"]
        call("POST", f"/media/{media_id}", {"alt_text": alt, "title": alt})

    post = {
        "title": meta["title"],
        "slug": slug,
        "status": a.status,
        "content": content,
        "excerpt": meta.get("description", ""),
        "categories": [CATEGORY_BLOG],
        "featured_media": media_id,
    }
    if a.date:
        post["date"] = a.date
    res = call("POST", "/posts", post)
    print(f"{res['status']}: {res['link']} (ID {res['id']}, Datum {res['date']}, Bild {media_id})")


if __name__ == "__main__":
    main()
