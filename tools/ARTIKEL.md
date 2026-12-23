# Täglicher Artikel für greenbody.de

Ablauf für den täglichen Artikel. Ein Lauf = genau ein neuer Artikel. Rollen und Grenzen des Laufs: `tools/CHEF.md`.

## Vorab: läuft unbeaufsichtigt

Der Lauf startet abends ohne dass jemand zusieht. Deshalb nichts tun, was auf eine Freigabe wartet:
Recherche über die Websuche und das Web-Abruf-Werkzeug, nicht über `curl` aus dem Container (das Netz
der Umgebung ist eingeschränkt; erlaubt sind u. a. pubmed.ncbi.nlm.nih.gov, pmc.ncbi.nlm.nih.gov,
www.cochrane.org, www.dge.de, jamanetwork.com, greenbody.de und der Gemini-Bilder-Host). Keine neuen Netzwerk-
Freigaben anfragen. Ist eine Quelle nicht erreichbar, eine andere nehmen. Das gilt auch für die Unteragenten:
diesen Absatz in deren Auftrag mitgeben.

## 1. Thema wählen

- `tools/redaktionsplan.md` öffnen und das oberste Thema mit Status `offen` nehmen.
  Die vier Rubriken sollen sich abwechseln: nicht zweimal hintereinander dieselbe Rubrik.
- Vorher mit `ls content/` prüfen, dass es das Thema noch nicht gibt. Kein zweiter Artikel zum selben Hauptkeyword.
- Zusätzlich die Live-Seite prüfen, dort stehen über 100 Beiträge, die es im Repo nicht gibt:
  `curl -s "https://greenbody.de/wp-json/wp/v2/posts?per_page=100&page=1&_fields=slug,title"` (und `page=2`).
  Gibt es zum Hauptkeyword schon einen Beitrag (z. B. `/c/hiit/`, `/c/intervallfasten-16-8/`), das Thema im
  Plan auf `gestrichen` setzen (mit Grund) und das nächste nehmen.
- Sind weniger als 5 Themen offen: mit Ubersuggest nachfüllen (siehe unten), mindestens 10 neue Zeilen.

### Ubersuggest

- Immer Deutschland: `locId: 2276`, `language: "de"`.
- `keyword_suggestions` mit 1 bis 3 Startbegriffen aus den Rubriken. Die Antwort ist sehr lang:
  am besten in einem Unteragenten abrufen oder die gespeicherte Datei mit `jq` auswerten, nicht ungefiltert lesen.
- Gute Themen: Suchvolumen ab etwa 300 im Monat, SEO-Schwierigkeit (sd) höchstens 40, Informationssuche
  (keine Markennamen, keine reinen Produktsuchen, nichts mit Krankheiten oder Medikamenten).
- Für das gewählte Thema 5 bis 10 verwandte Suchbegriffe und Fragen notieren (aus derselben Antwort).
  Die kommen als Zwischenüberschriften und in die FAQ.
- Tageslimit beachten (`user_limits`, Feld `reports`). Pro Lauf reichen 1 bis 3 Abfragen.

## 2. Artikel schreiben (Agent: Opus 5.5, effort medium)

Den Text schreibt ein Unteragent (`model: opus`, `effort: medium`). Er bekommt: Thema, Hauptkeyword,
Nebenkeywords, Rubrik, Dateiname, diese Anleitung und die Liste der vorhandenen Artikel für interne Links.

Vorgaben für den Text:

- Datei `content/<slug>.html`, Kopf wie in der README beschrieben:

  ```
  ---
  title: Intervallfasten 16:8: So funktioniert es wirklich
  url: /c/<slug>/
  type: artikel
  category: Ernährung
  date: JJJJ-MM-TT
  updated: JJJJ-MM-TT
  image: <slug>.webp
  description: 140 bis 160 Zeichen, mit Hauptkeyword, ohne Anführungszeichen
  ---
  ```

  `category` ist genau eine von: `Ernährung`, `Keto & Low Carb`, `Fitness`, `Schlaf`.
  Der Slug: Kleinbuchstaben, Bindestriche, ä→ae, ö→oe, ü→ue, ß→ss. Titel höchstens 60 Zeichen.
- Länge 1200 bis 1800 Wörter. Du-Form, klar und alltagsnah, kurze Absätze, keine Floskeln,
  keine Werbesprache. Zeichensetzung wie in einer Zeitschrift, sparsam mit Gedankenstrichen.
- Aufbau: Einstieg mit der Antwort auf die Suchfrage in den ersten zwei, drei Sätzen (kein `<h1>`,
  den setzt das Layout). Dann 5 bis 8 Abschnitte mit `<h2 id="...">` (IDs klein, mit Bindestrichen,
  eindeutig), bei Bedarf `<h3>`. Listen und eine Tabelle, wo es hilft. Am Ende ein Abschnitt
  „Häufige Fragen“ (`<h2 id="haeufige-fragen">`, darin 3 bis 5 Fragen als `<h3>`) und ein kurzes Fazit.
- Das Titelbild baut das Layout automatisch über dem Text ein. Im Text kein `<img>` dafür setzen.
- 2 bis 4 interne Links auf passende vorhandene Artikel (Adresse aus dem `url`-Feld der Datei, z. B.
  `<a href="/ketose/">Ketose</a>`). Nur Links auf Seiten, die es gibt.
  Vor dem Schreiben `python3 tools/live_slugs.py` laufen lassen: interne Links dürfen auch auf alle
  Adressen aus `tools/live_urls.txt` zeigen (Beiträge und Seiten der Live-Seite, z. B. `/c/hiit/`, `/keto-rechner/`).
- Erlaubtes HTML: `p, h2, h3, ul, ol, li, strong, em, a, table, thead, tbody, tr, th, td, blockquote`.
  Keine Inline-Styles, keine Skripte.

Fachliche Regeln (Gesundheitsthemen, hier wird genau hingeschaut):

- Nur Aussagen, die gut belegt sind. Zahlen und Studienergebnisse nur nennen, wenn die Quelle bekannt
  und geprüft ist (Websuche, Originalquelle: Fachgesellschaften wie DGE, RKI, WHO, Cochrane, Studien
  auf PubMed). Nichts erfinden, keine ausgedachten Studien oder Zitate.
- Am Ende ein Abschnitt `<h2 id="quellen">Quellen</h2>` mit 3 bis 6 verlinkten Originalquellen
  (`rel="noopener"`, `target="_blank"`). Jede URL muss vorher wirklich aufgerufen worden sein.
- Keine Heilversprechen, keine Diagnosen, keine Dosierungsempfehlungen für Medikamente. Wo es passt,
  ein Satz, für wen das Thema nicht geeignet ist (Schwangere, Vorerkrankungen, Essstörungen) und dass
  im Zweifel ärztlicher Rat sinnvoll ist.
- In normalen Wissensartikeln keine Partnerlinks und keine Produktempfehlungen mit Markennamen.
  Ausnahme: Ratgeber und Vergleiche, die der Planer ausdrücklich als Kaufberatung beauftragt.
  Dafür gelten die Regeln für Amazon-Partnerlinks in `tools/CHEF.md`.
  Solche Beiträge bekommen im Kopf `type: ratgeber`, nur dort lässt `tools/check.py` Amazon-Links zu:
  höchstens 8, der Linktext endet mit einem Sternchen (`*`), sie zählen nicht als Quellen. Der Pflichtsatz
  „Als Amazon-Partner verdiene ich an qualifizierten Verkäufen“ steht genau einmal, als eigener Absatz direkt
  vor `<h2 id="haeufige-fragen">` (nicht im FAQ-Teil). Der Text muss außerdem den Hinweis „nicht selbst
  getestet“ enthalten.
- Keine internen Notizen im Text („laut Recherche“, „Keyword“, „SEO“, „KI“).

## 3. Titelbild (Gemini)

- `Gemini_Bilder.generate_image`, `aspect_ratio: "16:9"`, `image_size: "2K"`, Standardmodell.
- Prompt auf Englisch: redaktionelles Foto passend zum Thema, natürliches Licht, ruhig, frische grüne
  Akzente, **kein Text, keine Logos**. Menschen nur von hinten oder ohne erkennbares Gesicht.
  Keine Vorher-Nachher-Körperbilder.
- Bild ansehen (Read auf die heruntergeladene Datei). Bei Schrift im Bild, verformten Händen oder
  unpassendem Motiv neu erzeugen, höchstens drei Versuche.
- Umwandeln und ablegen:

  ```bash
  python3 tools/bild.py <download-url-oder-datei> <slug>
  ```

  Das erzeugt `assets/img/<slug>.webp` (1600 x 900).

## 4. Prüfung (zweiter Agent: Opus 5.5, effort medium)

Ein zweiter, unabhängiger Unteragent bekommt nur die fertige Datei und diese Anleitung, nicht die
Notizen des Autors. Er prüft und meldet Befunde mit Zeile und Vorschlag:

1. Fakten: jede Zahl und jede Gesundheitsaussage gegen die verlinkten Quellen und eine eigene
   Websuche. Quellen-Links aufrufen: erreichbar und belegen sie die Aussage?
2. Sprache: Rechtschreibung, Grammatik, holprige oder aufgeblasene Sätze, Wiederholungen.
3. Regeln aus Abschnitt 2: Aufbau, Länge, interne Links, keine Heilversprechen, keine internen Notizen.
4. Suchabsicht: beantwortet der Artikel die Frage hinter dem Hauptkeyword besser als ein Standardtext?

Zum Schluss jede Quellen-URL einmal abrufen (Status 200, richtige Seite). Für die erlaubten Hosts geht das
mit `curl -sL -o /dev/null -w "%{http_code}\n" <url>`, sonst über das Web-Abruf-Werkzeug. Ein Link, der sich
nicht abrufen lässt, fliegt raus.

Befunde einarbeiten. Bei fachlichen Fehlern nach der Korrektur die betroffene Stelle noch einmal
gegenlesen. Was sich nicht belegen lässt, fliegt raus.

## 5. Bauen, prüfen, veröffentlichen

```bash
python3 tools/build.py
python3 tools/check.py      # muss „alles in Ordnung“ melden
```

- Auf greenbody.de veröffentlichen (WordPress, freigegeben von Haris am 18.12.2026):

  ```bash
  python3 tools/wp_post.py content/<slug>.html --alt "<kurze Bildbeschreibung>"
  ```

  Das lädt das Titelbild hoch und legt den Beitrag in der Kategorie „Blog“ unter `/c/<slug>/` an.
  Der Login liegt in der Umgebung „Greenbody“ und wird automatisch mitgeschickt. Pro Tag genau ein
  Beitrag: gibt es heute schon einen, mit `--date` auf den nächsten freien Tag legen (`--status future`).
  Danach die Adresse einmal abrufen (Status 200) und prüfen, dass interne Links nicht ins Leere gehen.
- Im Redaktionsplan das Thema auf `erledigt` setzen, mit Datum und Dateiname.
- Commit („Neuer Artikel: <Titel>“) und Push auf den Arbeitsbranch. Der Push baut zusätzlich die
  Vorschau der statischen Seite (Branch `hostinger-preview`).
- Schlägt etwas fehl (Limit, Werkzeug nicht erreichbar, Prüfung nicht bestanden): nichts Halbfertiges
  pushen, kurz melden.
