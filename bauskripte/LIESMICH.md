# Bauskripte

Die elf Leistungsseiten und die Navigation auf allen Seiten sind
**erzeugt, nicht von Hand geschrieben**. Diese Skripte erzeugen sie.

    dienste.py   die Texte: DIENSTE für die Seiten mit einem Abschnitt,
                 WEBDESIGN für /webdesign/, BARRIERE für
                 /barrierefreiheit/ samt Kurzcheck-Werkzeug
    nav.py       das Menü im Kopf, aus einem einzigen Präfix gebaut
    bauen.py     baut die acht Einzelseiten, /webdesign/ und
                 /barrierefreiheit/
    bauen2.py    zieht Kopf, Schlussblock, Sprungmarke und
                 Nach-oben-Knopf auf allen Seiten nach
    start.py     baut die Leistungssektion der Startseite
    pruef.py     prüft alle Seiten: Verweise, Sprungmarken, doppelte Ids

Zwei Skripte rechnen Bilder statt Seiten. Sie laufen **nur bei Bedarf**,
nicht bei jedem Bauen – ihr Ergebnis liegt fertig in `img/`:

    sterne.py    der Sternenhimmel im Kopfbereich  → img/sterne.svg
    wellen.py    die Texturen der fünf Karten      → img/welle-*.svg

Alle vom **Projektordner** aus ausführen, nicht aus diesem Ordner:

    python3 bauskripte/bauen.py
    python3 bauskripte/bauen2.py
    python3 bauskripte/start.py
    python3 bauskripte/pruef.py

Reihenfolge beachten: `bauen.py` liest den Kopf aus `kontakt/index.html`
und verteilt ihn weiter. (Bis zum 18.12.2026 kam er aus `check/index.html`;
dort steht seither nur noch eine Weiterleitung ohne Kopf.) Wer eine Leistung ändern will, ändert
`dienste.py` und lässt neu bauen – sonst laufen Seite und Tabelle
auseinander.

Die Beschreibungen im `<head>` stehen als eigene Tabelle `BESCHREIBUNG`
in `dienste.py` – automatisch gekürzte Einleitungen brachen mitten im
Satz ab. **Nicht erzeugt** und also von Hand zu pflegen sind
`/ueber/`, `/kontakt/`, Impressum und Datenschutz sowie die drei
Weiterleitungen `/leistungen/`, `/umsetzung/` und `/check/`; von
diesen Seiten werden nur Kopf und Fuß nachgezogen. Die Kontakttafel
am Seitenende bekommen sie nur, wenn sie nicht in `OHNE_TAFEL`
stehen – Startseite, Impressum und Datenschutz stehen dort drin.

## Die Kartentexturen austauschen

`wellen.py` rechnet fünf SVG-Dateien, eine je Leistungskarte. Jede
besteht aus siebzehn Bändern: der Fläche zwischen zwei Sinuskurven, mit
einem schmalen hellen Kamm an der Oberkante und einem Abfall nach unten.
Jedes vierte Band ist ein Schatten statt eines Kamms – ohne die dunklen
Täler wäscht sich die Fläche aus und sieht aus wie Nebel, nicht wie
Stoff. Kein einziger Weichzeichner: Ein `<filter>` müsste der Browser
bei jeder Größe neu rastern, ein Verlauf nicht. 18 bis 21 KB je Datei,
gezippt gut 4.

Der Zufall hat einen festen Startwert, also kommt bei jedem Lauf
dieselbe Datei heraus. Wer die Farben ändern will, ändert `TOENE` in
`wellen.py` **und** `--f1`/`--f2` bei `.karte--<name>` in `stil.css` –
sonst laufen Textur und Rückfallverlauf auseinander.

Wer eine ganz andere Textur will, legt sie unter demselben Namen nach
`img/` (`welle-webdesign.svg`, `-barriere`, `-app`, `-ki`, `-social`).
Am CSS ist nichts zu tun: `background-size` steht auf `cover`, die Maße
sind also beliebig. **Danach den Kontrast nachmessen** – weißer Text auf
der Karte muss über 4,5:1 bleiben. Mit den gerechneten Texturen sind es
10,9 bis 14,4:1 (Titel und Zeile) und 12,9 bis 16,4:1 (Ziffernplatte),
gemessen mit verstecktem Text über jede Pixelzeile.

Fehlt eine Datei, bleibt die Karte richtig: Unter der Textur liegen im
`background-image` dieselben Verläufe wie vorher. Sie sind der Rückfall,
nicht Zierde.
