#!/usr/bin/env python3
"""Holt die Adressen aller veröffentlichten Beiträge und Seiten von greenbody.de.

Aufruf:  python3 tools/live_slugs.py
Schreibt die Pfade (z. B. /c/hiit/, /keto-rechner/) sortiert, einer pro Zeile,
nach tools/live_urls.txt. tools/check.py lässt interne Links auf diese Adressen zu.

Nur lesende Anfragen an die öffentliche REST-API, ohne Login. Schlägt eine
Anfrage fehl, bleibt die alte Datei unverändert und das Skript endet mit Exit-Code 1.
"""
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://greenbody.de/wp-json/wp/v2"
OUT = Path(__file__).resolve().parent / "live_urls.txt"


def fetch(kind):
    paths = []
    page = 1
    while True:
        url = f"{API}/{kind}?per_page=100&page={page}&_fields=link"
        req = urllib.request.Request(url, headers={"Accept": "application/json",
                                                   "User-Agent": "greenbody-live-slugs/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                data = json.load(r)
                total = int(r.headers.get("X-WP-TotalPages") or 1)
        except urllib.error.HTTPError as e:
            # WordPress antwortet hinter der letzten Seite mit 400 (rest_post_invalid_page_number)
            if e.code == 400 and page > 1:
                break
            raise
        for item in data:
            path = urllib.parse.urlsplit(item["link"]).path
            if not path.endswith("/"):
                path += "/"
            paths.append(path)
        if not data or page >= total:
            break
        page += 1
    return paths


def main():
    try:
        posts = fetch("posts")
        pages = fetch("pages")
    except (urllib.error.URLError, OSError, ValueError, KeyError) as e:
        sys.exit(f"Fehler beim Abruf von {API}: {e}\n{OUT.name} bleibt unverändert.")
    urls = sorted(set(posts + pages))
    if not urls:
        sys.exit(f"Keine Adressen erhalten, {OUT.name} bleibt unverändert.")
    tmp = OUT.with_suffix(".tmp")
    tmp.write_text("\n".join(urls) + "\n")
    tmp.replace(OUT)
    print(f"{len(urls)} Adressen ({len(posts)} Beiträge, {len(pages)} Seiten) -> tools/{OUT.name}")


if __name__ == "__main__":
    main()
