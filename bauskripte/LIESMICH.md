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
    hero.py      baut den Kopfbereich der Startseite; setzt die
                 Videolage nur ein, wenn img/hero-maske.mp4 da ist
    start.py     baut die Leistungssektion und die Fragen der
                 Startseite; FRAGEN ist die Tabelle dazu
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

## Die Kacheltexturen austauschen

Seit dem 18.12.2026 tragen die sechs Kacheln auf der Startseite zwei
mitgebrachte Fotos statt der gerechneten Wellen:

    img/textur-a.webp / .jpg   koerniges Flieder
    img/textur-b.webp / .jpg   weicher grauer Wirbel

Beide sind fast weiss. Die Farbe kommt aus der Toenung, die sich mit
`background-blend-mode: multiply` hineinmultipliziert; die Struktur des
Fotos bleibt dabei stehen. Die sechs Varianten entstehen aus drei
Stellschrauben, nicht aus sechs Dateien: `--bild` (welches Foto),
`--ton` (die Farbe), `--sicht` (der Ausschnitt), `--dreh` (`scaleX(-1)`
oder `rotate(180deg)`) und `--richtung` (woher der Leseschleier kommt).
Alles steht bei `.kachel--<name>` in `stil.css`.

**Ein anderes Foto einsetzen:** unter demselben Namen nach `img/` legen,
als WebP *und* als JPEG. `background-size` steht auf `cover`, die Masse
sind also beliebig; 1100x760 reicht fuer die doppelte Pixeldichte.
Danach **den Kontrast nachmessen** - weisser Text muss ueber 4,5:1
bleiben. Mit den jetzigen Fotos sind es 7,9 bis 15,5:1 (Titel und
Zeile), 13,7 bis 19,2:1 (Ziffernplatte) und 5,4:1 (die mintfarbene
Beschriftung des Kurzchecks).

**Starkes Filmkorn vorher weichzeichnen.** Textur A kostete unbehandelt
150 KB statt 20, weil Korn sich nicht komprimieren laesst - und auf
Kachelgroesse verkleinert sieht man es ohnehin nicht mehr. 0,6 px
Gaussscher Weichzeichner vor dem Speichern loesen das; das Korn kommt im
CSS als 180-px-Kachel zurueck, wo es nichts kostet.

**Zur Lizenz:** Die beiden Fotos kamen als ZIP mit EPS und JPG und
SEO-Ordnernamen, ohne Lizenzdatei - das Format einer Stockseite. Wer sie
behaelt, sollte den Lizenznachweis dazulegen. Die uebrigen Flaechen der
Seite (Sternenhimmel, Bandverlauf) sind aus genau diesem Grund
gerechnet und nicht gekauft.

## Was es hier nicht mehr gibt

`wellen.py` und `img/welle-*.svg` haben die Kacheln am Vormittag des
18.12.2026 getragen: je Kachel ein gerechnetes SVG aus siebzehn
Baendern. Sie sind am selben Tag den beiden mitgebrachten Fotos
gewichen und geloescht. In der Git-Geschichte liegen sie noch.

Ebenso `muster.py` und `img/linienmuster.svg` - das Linienmuster soll
auf dieser Seite nicht wieder vorkommen.

## vorschaubild.html

Die Vorlage f&uuml;r `img/vorschaubild.png`, das Bild beim Teilen auf LinkedIn
und im Messenger. Eine gew&ouml;hnliche HTML-Datei: 1200 x 630, die Schriften
und der Verlauf kommen aus `css/stil.css`, das Logo steht als SVG darin.

Neu bauen: die Datei ins Wurzelverzeichnis legen, mit einem lokalen Server
&ouml;ffnen (`python3 -m http.server`, sonst findet sie die Schriften nicht),
den Browser auf genau 1200 x 630 stellen und abfotografieren. Danach die
Datei im Wurzelverzeichnis wieder l&ouml;schen.

Wer den Text &auml;ndert, &auml;ndert auch `og:image:alt` in `bauen.py` und auf
der Startseite &ndash; der Alt-Text beschreibt, was auf dem Bild steht.
