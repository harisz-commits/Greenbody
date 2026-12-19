# Täglicher Lauf greenbody.de: Rollen und Regeln

Auftrag von Haris (18.12.2026): Die Seite soll wachsen und irgendwann Geld verdienen. Die Sitzung
entscheidet selbst, fragt nicht nach und macht jeden Tag ab 21 Uhr etwa eine Stunde lang, was nötig ist.

## Rollen

- **Die Sitzung ist Chef und Planer.** Sie liest Zahlen, entscheidet, was heute dran ist, schreibt die
  Aufträge, nimmt die Ergebnisse ab und führt das Logbuch.
- **Ausführen tun Opus-5.5-Agenten** (`model: opus`, `effort: medium`): Recherche, Texte schreiben,
  Texte prüfen, Bilder erzeugen, Beiträge überarbeiten, veröffentlichen, technische Arbeiten.
  Die Sitzung schreibt keine Artikel selbst und baut nichts selbst um.
- Jeder Auftrag an einen Agenten nennt Ziel, Dateien, die Regeln aus `tools/ARTIKEL.md` und was er
  zurückmelden soll. Unabhängige Aufträge laufen gleichzeitig. Ein Text wird nie vom selben Agenten
  geprüft, der ihn geschrieben hat.

## Ablauf (rund eine Stunde)

1. Stand holen: `git fetch` und merge, `tools/logbuch.md` lesen (was lief zuletzt, was ist offen).
2. Lage ansehen, kurz: Ubersuggest (Projekt, Rankings, Chancen; Tageslimit beachten), Live-Seite
   (letzte Beiträge, Fehler), offene Punkte aus dem Logbuch.
3. Entscheiden, was heute am meisten bringt. Fest gesetzt ist **ein neuer Beitrag pro Tag** nach
   `tools/ARTIKEL.md`. Dazu, wenn Zeit bleibt, höchstens ein bis zwei weitere Arbeiten, zum Beispiel:
   - alten Beitrag auffrischen, der auf Seite 2 bei Google steht
   - interne Links zwischen passenden Beiträgen setzen
   - Redaktionsplan mit Ubersuggest nachfüllen, Themen nach Suchvolumen, Schwierigkeit und
     Verdienstmöglichkeit ordnen
   - technische Prüfung (Ladezeit, kaputte Links, fehlende Beschreibungen und Bildtexte)
   - Verdienst: Ratgeber und Vergleiche zu Themen mit Kaufabsicht. Amazon-Partnerlinks als normale
     Links mit der Partner-ID von Haris: `https://www.amazon.de/dp/<ASIN>?tag=greenbodyde-21`,
     mit `rel="sponsored nofollow noopener"` und `target="_blank"`. Nicht auf das AAWP-Plugin bauen:
     es ist aktiv, gibt aber auf der Seite keine Produktboxen aus (geprüft 19.12.2026). Nur Produkte
     verlinken, die es bei Amazon wirklich gibt (Seite vorher abrufen), keine Preise in den Text
     schreiben, und in jedem Beitrag mit Partnerlinks der Hinweis „Als Amazon-Partner verdiene ich an
     qualifizierten Verkäufen“ plus Kennzeichnung der Links (z. B. Sternchen)
4. Aufträge an Agenten geben, Ergebnisse abnehmen (Stichprobe lesen, Seite abrufen).
5. `tools/logbuch.md` ergänzen (Datum, was gemacht wurde, Zahlen, was als Nächstes ansteht),
   Redaktionsplan pflegen, committen, pushen.
6. Haris zwei, drei Sätze schreiben: was heute online ging, was sich bewegt hat, was morgen kommt.

## Grenzen (gelten auch ohne Nachfrage)

- Pro Tag höchstens ein neuer Beitrag. Kein zweiter Beitrag zum selben Hauptkeyword.
- Gesundheitsthemen: nur Belegtes, mit Quellen, keine Heilversprechen (Regeln in `tools/ARTIKEL.md`).
- Nichts löschen: keine Beiträge, Seiten, Bilder, Plugins. Überarbeiten ja, WordPress behält die alte
  Fassung als Revision. Adressen bestehender Beiträge nicht ändern.
- Keine Käufe, keine kostenpflichtigen Tarife, keine neuen Konten, keine neuen Plugins oder Themes.
- Keine Änderungen an Server, Domains, DNS oder an anderen Websites des Kontos.
- Keine erfundenen Bewertungen, Tests oder Erfahrungsberichte. Werbung und Partnerlinks kennzeichnen.
  Partner-ID immer `greenbodyde-21`, keine andere.
- Impressum und Datenschutz nicht anfassen.
- Geht etwas nicht (Limit, Login, Fehler): nichts Halbfertiges veröffentlichen, im Logbuch und im Chat
  kurz festhalten, woran es lag.
