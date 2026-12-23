# Logbuch greenbody.de

Neueste Einträge oben. Pro Lauf: was gemacht wurde, Zahlen, was als Nächstes ansteht.

## 18.12.2026

- Direktes Posten auf greenbody.de eingerichtet (WordPress, `tools/wp_post.py`).
- Sechs Artikel veröffentlicht, je einer pro Tag: Brusttraining zuhause (10.12.), REM-Schlaf verbessern
  (11.12.), Ketose und Intervallfasten (12.12.), Mit Protein abnehmen (13.12.), Cardio-Training zuhause
  (14.12.), Besser einschlafen (18.12.).
- Entschieden: der neue Artikel „Intervallfasten 16:8“ bleibt nur im Repo. Auf der Live-Seite steht unter
  `/c/intervallfasten-16-8/` schon ein Beitrag vom 25.10.2026, ein zweiter würde ihm Konkurrenz machen.
- Stand Live-Seite: rund 117 Beiträge, alle in der Kategorie „Blog“. Kein SEO-Plugin aktiv, AAWP
  (Amazon-Affiliate) ist aktiv.

- 19.12.: Amazon-Partner-ID von Haris ist `greenbodyde-21`. Die Live-Seite nutzt sie schon (Fitness-Uhren-
  Ratgeber: 20 Amazon-Links, alle mit dieser ID). AAWP gibt keine Produktboxen aus, also normale Links nehmen.

## 19.12.2026 – Amazon-Links geprüft und korrigiert

- Bestand: 31 Inhalte (28 Beiträge, 3 Seiten) mit 103 Partnerlinks, fast nur Suchlinks (`/s?k=`), kein AAWP, keine `/dp/`-Links.
- Geändert in 30 Inhalten (alles außer /datenschutz/): alle Partnerlinks haben jetzt `tag=greenbodyde-21`, `target="_blank"`, `rel="sponsored nofollow noopener"`; am Ende steht der Absatz „* Partnerlink. Als Amazon-Partner verdiene ich an qualifizierten Verkäufen."
- besser-schlafen-die-besten-tipps: zwei amzn.to-Kurzlinks liefen auf die fremde ID `greenbody-schlaf-21`, ersetzt durch Suchlinks „Beurer Tageslichtlampe" (+ „kompakt").
- Entfernt, weil Amazon das Produkt nicht führt: GlucoMen areo GK (ketose-messgeraet, 2x, Text verweist jetzt auf Apotheken), eufy Smart Scale P3 (koerperfettwaage).
- Stand danach: 100 Partnerlinks. Stichprobe von vier Beiträgen auf der Live-Seite: alle Links richtig, kein amzn.to.
- Nicht prüfbar: Amazon hat 74 von 79 Adressen für automatische Abrufe gesperrt. Ob die Suchlinks passende Treffer zeigen, ist offen (gesehen und in Ordnung nur Garmin CIRQA, Oura Ring 4, FreeStyle-Keton-Teststreifen).

## 19.12.2026 – Tageslauf

- Online: „Intervallfasten 14:10: Die sanfte Variante" (Keyword „intervallfasten 14 10", 1900 Suchen, sd 15), https://greenbody.de/c/intervallfasten-14-10/ (ID 938). Autor-Agent, unabhängiger Prüf-Agent (u. a. Teilnehmerzahl der Feuerwehrstudie korrigiert, Aussagen entschärft), Titelbild Gemini im ersten Versuch.
- Amazon-Nacharbeit: Pflichtsatz in 28 Beiträgen vor den FAQ-Abschnitt verschoben, steht nicht mehr im FAQ-JSON-LD. muskelaufbau-zuhause und jojo-effekt haben keine FAQ-Daten, unverändert.
- „Madigan (2015)" in abnehmen-was-hilft: Der Link kommt aus gespeicherten Quellendaten des Themes, per REST nicht erreichbar. Haris muss ihn im Backend auf https://pubmed.ncbi.nlm.nih.gov/26293454/ ändern.
- Ausgangswerte Ubersuggest (Deutschland): 273 Suchbegriffe in den Top 100 (fast alle Platz 50–95), geschätzt 3 Besucher/Monat, Domain-Autorität 2, 35 Backlinks von 25 Domains. Beste Plätze: „besseres schlafen" 17 (1900 Suchen, /c/besser-schlafen-die-besten-tipps/), „ketorechner" 15 (390, Startseite), „ketonwerte messen" 31 (/ketose/), „high protein low carb rezepte" 52 (1900, /c/rezepte/).
- Ubersuggest-Projekt für greenbody.de geht nicht: Tarif erlaubt ein Projekt, belegt durch finvallo.com (nicht anfassen). Rankings über `domain_keywords` verfolgen.
- check.py prüft interne Links nur gegen `content/`: Links auf Beiträge, die nur live existieren, fallen durch. Deshalb hat der neue Artikel nur drei interne Links.

## 20.12.2026 – Tageslauf

- Online: „Beintraining zuhause: Plan für starke Beine" (Keyword „beine training zuhause", 880 Suchen, sd 22), https://greenbody.de/c/beintraining-zuhause/ (ID 942). Prüfer hat zwei Studienaussagen korrigiert (Ralston 2018 zur Trainingshäufigkeit, Nunes 2024 zum Nordic Curl) und Unbelegtes entschärft.
- Aufgefrischt: /c/besser-schlafen-die-besten-tipps/ (Platz 17 für „besseres schlafen"): sechs interne Links zu den Schlaf-Beiträgen, zwei neue FAQ-Fragen (jetzt 8), Excerpt gesetzt (war leer). Der Beitrag war am 19.12. schon inhaltlich überarbeitet, fachlich nichts zu korrigieren. Ranking frühestens in 2 bis 4 Wochen wieder ansehen.
- Technik: `tools/live_slugs.py` schreibt alle Live-Adressen nach `tools/live_urls.txt` (138), `check.py` akzeptiert interne Links darauf. Vor jedem Artikel einmal laufen lassen.
- Merker: PubMed zeigt dem Container nur eine Browserprüfung, PMC geht meist nach Wiederholung. Agenten sollen PMC-Volltexte nehmen.
- Offen aus der Auffrischung: Im Arzt-Abschnitt von „Besser schlafen" steht „mindestens einen Monat" als Grenze für Insomnie (ICD-10); neuere Kriterien nennen drei Monate. Gegen die S3-Leitlinie prüfen, sobald eine lesbare Quelle da ist.

## 21.12.2026 – Tageslauf

- Online: „Muskelaufbau für Frauen: die richtige Ernährung" (Keyword „frau muskelaufbau ernährung", 720 Suchen, sd 21), https://greenbody.de/c/muskelaufbau-frauen-ernaehrung/ (ID 967). Prüfer hat u. a. die Einordnung von Iraki 2019 (gilt für Bodybuilder in der Aufbauphase), Aussagen zu Zyklus und Rekomposition und das Rechenbeispiel zur Energieverfügbarkeit entschärft. 8 Quellen statt 6, vom Planer zugelassen.
- Interne Links: 22 ältere Inhalte (19 Beiträge, 3 Seiten) verlinken je einmal auf einen der acht Dezember-Beiträge (18 Links) oder auf /keto-rechner/ (4 Links). Der Rechner war schon aus sieben Inhalten verlinkt. Bericht: scratchpad links/bericht.md (flüchtig).
- Redaktionsplan: 14 neue Themen (Nr. 22 bis 35, je mit verwandten Suchbegriffen), Reihenfolge Ernährung, Schlaf, Fitness, Keto im Wechsel. Größte: kniebeugen 22200, low carb abendessen 9900, low carb frühstück 6600. Nr. 14 „intervallfasten zeiten" gestrichen (Abschnitt in /c/intervallfasten/).
- Ubersuggest: 3 von 150 Berichten am Tag verbraucht.

## 22.12.2026 – Tageslauf

- Online: „Schlafhygiene: 10 Regeln für besseren Schlaf" (Keyword „schlafhygiene", 2900 Suchen, sd 11), https://greenbody.de/c/schlafhygiene/. Prüfer hat zwei Quellen ersetzt (die PMC-Seite des Ärzteblatt-Artikels PMC10840130 zeigt einen fremden Abstract, nicht mehr verlinken), Unbelegtes gestrichen und mehrere Aussagen auf den Stand der Studien zurückgenommen.
- „Besser schlafen" (Post 90): Insomnie-Definition korrigiert (drei Nächte pro Woche über drei Monate, Beleg Edinger 2021, PMC7853211), mit Hinweis, nicht so lange mit dem Arztbesuch zu warten.
- Kaufratgeber: Entscheidungsgrundlage in `tools/kaufratgeber.md` (10 Themen). Top 3: Walking Pad (9900 Suchen, sd 12), verstellbare Kurzhanteln (6600, sd 21), Klimmzugstange Türrahmen (14800, sd 22). Seite 1 für die Hauptbegriffe ist mit Autorität 2 vorerst unwahrscheinlich, Einstieg über Unterbegriffe. Format: Kaufberatung mit Hinweis „nicht selbst getestet", kein „Test" im Titel, nur Amazon-Suchlinks.
- Entschieden: erster Kaufratgeber wird das Walking Pad, als Tagesbeitrag am 23.12.

## 23.12.2026 – Tageslauf (Beitrag noch nicht online)

- Kaufberatung „Walking Pad kaufen: Worauf es wirklich ankommt" ist geschrieben und geprüft (Urteil: veröffentlichen ja), aber NICHT online: Es fehlt das Titelbild. Fertiger Text liegt in `tools/entwuerfe/walking-pad-kaufen.html` (für die Veröffentlichung nach `content/` kopieren, Bild nach `assets/img/walking-pad-kaufen.webp`).
- Grund: Gemini-Bilder meldet „402: prepayment credits are depleted". Haris muss in Google AI Studio Guthaben aufladen. Ersatzversuch über Higgsfield (1 von 4 Credits verbraucht, 3 übrig): Bild ist erzeugt (Job b2381fb0-6ea2-4ade-b128-ec76d85570bb), aber der Bild-Host d8j0ntlcm91z4.cloudfront.net ist im Netz der Umgebung nicht freigegeben. Freigabe bei Haris angefragt.
- Technik: `check.py` erlaubt bei `type: ratgeber` Amazon-Links mit festen Regeln (nur www.amazon.de, tag greenbodyde-21, rel/target, Sternchen, höchstens 8, Pflichtsatz genau einmal vor den FAQ, Hinweis „nicht selbst getestet"). Regeln stehen auch in ARTIKEL.md.
- Im Text fehlt bewusst der Abschnitt „Was unabhängige Tests sagen": test.de und andere Testportale sind von hier gesperrt.

Als Nächstes:
- Zuerst: Walking-Pad-Beitrag veröffentlichen, sobald ein Titelbild da ist (Gemini wieder mit Guthaben oder Higgsfield-Host freigegeben). Nach dem Veröffentlichen auf der Live-Seite prüfen: rel/target der Amazon-Links erhalten, Pflichtsatz nicht im FAQ-JSON-LD, Theme-Hinweis auf Affiliate-Links oben sichtbar. Dann aus /c/schritte-pro-tag/ und /c/abnehmen-ohne-sport/ verlinken.
- Ohne Bildwerkzeug kein neuer Beitrag: Dann den Tag für Arbeiten ohne Bild nutzen (Auffrischungen, interne Links, Rankings).
- Danach weiter im Plan: #11 Schultertraining zuhause.
- Rankings am 27.12. mit `domain_keywords` ansehen (Ausgangswerte im Eintrag vom 19.12.).
- Offen bei Haris: Gemini-Guthaben aufladen; Amazon-Provision und Obergrenze für Sportgeräte im Partnerkonto nachsehen; die sieben Walking-Pad-Suchlinks im Browser ansehen; Madigan-Quellenlink im Backend; Preisquelle „Amazon.de (26.10.2026)" unter der Waagen-Tabelle.
