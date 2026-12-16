# Bauskripte

Die zehn Leistungsseiten und die Navigation auf allen Seiten sind
**erzeugt, nicht von Hand geschrieben**. Diese Skripte erzeugen sie.

    dienste.py   die Texte: DIENSTE für die Seiten mit einem Abschnitt,
                 WEBDESIGN für die vierteilige Seite /webdesign/,
                 EXTRA_KARTEN für deren Karten in der Übersicht
    nav.py       der Navigationsblock, aus einem einzigen Präfix gebaut
    bauen.py     baut die sieben Einzelseiten und /webdesign/
    bauen2.py    baut /leistungen/ und zieht Kopf und Schluss überall nach
    start.py     baut das Expertise-Raster der Startseite
    pruef.py     prüft alle Seiten: Verweise, Sprungmarken, doppelte Ids

Alle vom **Projektordner** aus ausführen, nicht aus diesem Ordner:

    python3 bauskripte/bauen.py
    python3 bauskripte/bauen2.py
    python3 bauskripte/start.py
    python3 bauskripte/pruef.py

Reihenfolge beachten: `bauen2.py` liest den Kopf aus `check/index.html`
und verteilt ihn weiter. Wer eine Leistung ändern will, ändert
`dienste.py` und lässt neu bauen – sonst laufen Seite und Tabelle
auseinander.

Die Beschreibungen im `<head>` stehen als eigene Tabelle `BESCHREIBUNG`
in `dienste.py` – automatisch gekürzte Einleitungen brachen mitten im
Satz ab. **Nicht erzeugt** und also von Hand zu pflegen sind
`/ueber/`, `/kontakt/`, `/check/`, Impressum und Datenschutz; von
diesen Seiten werden nur Kopf und Fuß nachgezogen. Die Kontakttafel
am Seitenende bekommen sie nur, wenn sie nicht in `OHNE_TAFEL`
stehen – Startseite, Impressum und Datenschutz stehen dort drin.
