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

## 23.12.2026 – Tageslauf

- Online: erste Kaufberatung „Walking Pad kaufen: Worauf es wirklich ankommt" (Keyword „walking pad test" 9900 Suchen, sd 12; Unterbegriffe Schreibtisch, leise, 150 kg, Steigung, ohne Strom), https://greenbody.de/c/walking-pad-kaufen/ (ID 974). Hinweis „nicht selbst getestet", 7 Amazon-Suchlinks mit greenbodyde-21, keine Marken und Preise. Live geprüft: alle 7 Links mit richtigem tag/rel/target, Pflichtsatz einmal und nicht im JSON-LD, Theme-Hinweis auf Affiliate-Links oben sichtbar.
- Prüfer hat u. a. die Schrittlängen-Studie (11 Personen) als Grundlage für die Lauffläche gestrichen, mechanische Laufbänder klar von Walking Pads getrennt und mehrere Studienaussagen genauer gefasst.
- Bild: Gemini-Bilder meldet „402: prepayment credits are depleted". Ersatz über Higgsfield (1 Credit, 3 übrig); Haris hat dafür den Host d8j0ntlcm91z4.cloudfront.net freigegeben. Solange Gemini leer ist: Higgsfield reicht noch für höchstens 3 Bilder.
- Technik: `check.py` erlaubt bei `type: ratgeber` Amazon-Links mit festen Regeln (nur www.amazon.de, tag greenbodyde-21, rel/target, Sternchen, höchstens 8, Pflichtsatz genau einmal vor den FAQ, Hinweis „nicht selbst getestet"). Regeln stehen auch in ARTIKEL.md.
- Im Text fehlt bewusst der Abschnitt „Was unabhängige Tests sagen": test.de und andere Testportale sind von hier gesperrt.
- Ubersuggest-Verbindung war am Ende des Laufs gestört (503), beim nächsten Lauf neu versuchen.

## 24.12.2026 – Tageslauf

- Online: „Schultertraining zuhause: Übungen mit und ohne Hanteln" (Keyword „schulter training zuhause", 720 Suchen, sd 18), https://greenbody.de/c/schultertraining-zuhause/. Plan Nr. 11 erledigt.
- Prüfer hat u. a. die Übertragung der Bankdrück-Messung auf Liegestütze entschärft, Studiengrenzen ergänzt (Ha, Lopes, Singer), unsichere Übungstipps gestrichen und einen internen Link entfernt (jetzt 4).
- Bild: Gemini weiter 402 (Guthaben leer), wieder Higgsfield, 1 Bild. Dort bleiben 2 Credits.
- Ubersuggest: unverändert 273 Keywords, Daten noch Stand November; „besseres schlafen" 17, „ketorechner" 15.
- Interne Links auf den Walking-Pad-Beitrag sind seit 23.12. gesetzt (schritte-pro-tag, abnehmen-ohne-sport, kalorienverbrauch-sport).

## 25.12.2026 – Tageslauf

- Online: „Die beste Schlafposition: Rücken, Seite oder Bauch?" (Keyword „beste schlafposition", 2400 Suchen, sd 13), https://greenbody.de/c/beste-schlafposition/. Plan Nr. 23 erledigt.
- Plan Nr. 21 (high protein low carb rezepte) als neuer Beitrag gestrichen: /c/rezepte/ (ID 486, „Low Carb & High Protein Rezepte") zielt selbst darauf. Besser diese Seite ausbauen.
- Prüfer hat im Schwangerschafts-Abschnitt eine nicht gedeckte Beruhigungsaussage gestrichen, die Seltenheit später Totgeburten aus der Quelle ergänzt und mehrere Studienbeschreibungen genauer gefasst.
- Interne Links auf den Schulter-Beitrag gesetzt: aus /c/liegestuetze/, /c/brusttraining-zuhause/, /c/muskelaufbau-zuhause/.
- Bild: Gemini weiter 402, wieder Higgsfield (1 Bild). Dort bleibt 1 Credit.

## 26.12.2026 – Tageslauf

- Online: „Schlafmangel: Symptome, Folgen und was hilft" (Keyword „schlafmangel symptome", 2900 Suchen, sd 16), https://greenbody.de/c/schlafmangel-symptome/. Plan Nr. 26 erledigt.
- Prüfer hat „Reizbarkeit" gestrichen (keine verlinkte Quelle trägt es), die Wochenend-Nachholstudie (Cheung 2025) korrekt dargestellt und den Geltungsbereich der 7-Stunden-Empfehlung (18 bis 60 Jahre) ergänzt.
- Interne Links auf /c/beste-schlafposition/ gesetzt: aus /c/schlafhygiene/, /c/besser-schlafen-die-besten-tipps/, /c/schnarchen/, /c/ruecken-staerken/.
- Bild: Gemini weiter 402. Letzter Higgsfield-Credit verbraucht. BEIDE BILDWERKZEUGE SIND JETZT LEER.

## 27.12.2026 – Tageslauf (kein neuer Beitrag: kein Titelbild möglich)

- Gemini-Bilder: 402 „prepayment credits are depleted". Higgsfield: 0 Credits. Deshalb nichts veröffentlicht.
- Kniebeugen-Artikel (22200 Suchen) geschrieben und unabhängig geprüft, liegt fertig in `tools/entwuerfe/kniebeugen.html`. Zum Veröffentlichen: Bild erzeugen (Prompt siehe unten), Datei nach `content/` verschieben, `date`/`updated` auf den Tag setzen, build/check, wp_post. Bild-Prompt: „editorial photo, bright living room in natural daylight, a person doing a bodyweight squat at the bottom position on an exercise mat, seen from the side and slightly behind so the face is not visible, thighs about parallel to the floor, heels flat, back straight, arms extended forward, plain sportswear without logos, wooden floor, green plant, light and airy, no text, no logos".
- /c/rezepte/ (ID 486) ausgebaut für „high protein low carb rezepte" (Platz 52): neuer Einstieg, Abschnitte „High Protein Mittagessen" und „Was hat viel Eiweiß und wenig Kohlenhydrate?" (Tabelle, Werte aus /c/eiweissreiche-lebensmittel/ und /c/kohlenhydrate-tabelle/), 3 neue FAQ (jetzt 9), 3 neue interne Links, Rezeptzahl 26 → 27 korrigiert; 2619 → 3308 Wörter. Live geprüft.
- Interne Links auf /c/schlafmangel-symptome/: aus /c/besser-einschlafen/, /c/durchschlafen/, /c/schlafphasen/, /c/schnell-einschlafen/.
- Rankings (domain_keywords, 100 Zeilen): unverändert gegenüber 19.12., Ubersuggest-Daten noch Stand November. „besseres schlafen" 17, „ketorechner" 15, „ketonwerte messen" 31, „ketose geruch" 32, „ketonwert tabelle" 43, „low fat high protein rezepte" 45, „high protein low carb rezepte" 52. Auffällig: /ketose/ rankt für viele Keton-Suchen auf 30 bis 60 → Kandidat für Auffrischung.

Als Nächstes:
- Zuerst Bild prüfen: Gemini einmal versuchen (Higgsfield nur, wenn `balance` mindestens 1 Credit zeigt). Geht es: Kniebeugen-Entwurf veröffentlichen (siehe oben), kein neuer Text nötig.
- Ohne Bild weiter KEIN neuer Beitrag. Dann stattdessen:
  1. /ketose/ (Seite) auffrischen für „ketonwerte messen" (31), „ketose geruch" (32), „ketonwert tabelle" (43), „fasten ketose" (46), „wann setzt die ketose ein" (47): fehlende Abschnitte/FAQ ergänzen, nur Belegtes.
  2. In /c/rezepte/ „Mehr als 100 Lebensmittel" korrigieren (der verlinkte Beitrag nennt 80).
  3. Nächsten Entwurf vorbereiten und prüfen lassen (#24 low carb frühstück 6600 oder #29 schlafzimmer temperatur 1900), damit nach dem Aufladen jeden Tag einer rausgehen kann. Höchstens ein Beitrag pro Tag bleibt.
- Rankings wieder am 3.1. ansehen (Ubersuggest braucht Zeit für die Dezember-Beiträge).
- Nächster Kaufratgeber frühestens ab 30.12.: verstellbare Kurzhanteln (braucht ebenfalls ein Bild).
- Offen bei Haris: Gemini-Guthaben aufladen (blockiert neue Beiträge seit 27.12.); Amazon-Provision und Obergrenze für Sportgeräte im Partnerkonto; die sieben Walking-Pad-Suchlinks im Browser ansehen; Madigan-Quellenlink im Backend; Preisquelle „Amazon.de (26.10.2026)" unter der Waagen-Tabelle.
