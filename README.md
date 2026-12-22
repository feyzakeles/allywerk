# Allywerk – Website

Die Website von Allywerk, veröffentlicht über GitHub Pages auf
https://allywerk.de

## Aufbau

    index.html          die Startseite
    ueber/              Über mich, mit Personenkarte und Prüfweise
    kontakt/            alle Wege zu Feyza
    webdesign/          zwei Abschnitte: Neu bauen, Dazu gehört
    barrierefreiheit/   drei Abschnitte: Die Prüfung, Kurzcheck
                        (mit dem Werkzeug), Umsetzung
    leistungen/         nur noch Weiterleitung auf /#expertise
    umsetzung/          nur noch Weiterleitung auf /barrierefreiheit/#…
    check/              nur noch Weiterleitung auf /barrierefreiheit/#…
    app/                ab hier je eine Seite pro Leistung, Inhalte in
    cms/                bauskripte/dienste.py, gebaut mit bauen.py
    ux-ui/
    hosting/
    seo/
    social-media/
    texte-und-bilder/
    ki-automatisierung/
    impressum.html      Impressum nach § 5 DDG
    datenschutz.html    Datenschutzerklärung
    css/stil.css        Schriften, Farben, Abstände
    js/navigation.js    Menü, Thema, Scrollstand, saubere Adressen
    js/fragen.js        das Akkordeon bei den Fragen (nur Startseite)
    js/kacheln.js       die wandernde Negativmaske über den Kacheln
    img/                Logo (hell und dunkel) und Favicon
    fonts/              die beiden Schriften, mitgeliefert
    CNAME               die Domain für GitHub Pages
    worker/kurzcheck.js Prüfdienst für Cloudflare – gehört NICHT auf die Website
    js/fremd/           jsPDF, mitgeliefert statt von einem CDN geladen
    sitemap.xml         13 URLs – ohne die drei Weiterleitungen,
                        ohne Impressum und Datenschutz (noindex)
    robots.txt          verweist auf die Sitemap
    .htaccess           nur für den Fall eines Umzugs auf Apache-Webspace

Kein Baukasten, keine Abhängigkeiten. JavaScript steckt nur in
`js/navigation.js`: das Menü im Kopf, der Umschalter für hell und
dunkel, der Scrollstand. Ohne die Datei funktioniert alles andere
weiter – „Leistungen“ ist selbst ein Link, Knopf und Feld stehen mit
`hidden` im HTML und werden erst im Skript freigeschaltet. `index.html`
doppelklicken reicht zum Anschauen. Zum Veröffentlichen den ganzen
Ordner auf den Webspace laden – oder einfach pushen, GitHub Pages
veröffentlicht `main` von selbst.

## Die Adressen

In der Adressleiste soll `allywerk.de/` stehen, nicht
`allywerk.de/index.html#seitenanfang`. Drei Dinge halten das:

- **Kein Verweis nennt `index.html`.** Vom Impressum, vom Datenschutz
  und von `/check` geht es mit `./` beziehungsweise `../` zurück auf
  die Startseite. Vorher stand dort `index.html#…`, und genau das
  landete in der Adresse.
- **`js/navigation.js` kürzt `/index.html` auf `/`** (replaceState) und
  nimmt `#seitenanfang` wieder heraus, sobald das Logo oder
  „Nach oben“ geklickt wurde. Die Sprungmarke steht weiter im href,
  damit es ohne JavaScript funktioniert – geteilt wird so ein Link nie.
- **`<link rel="canonical">` in allen Seiten.** `/` und
  `/index.html` liefern dasselbe; ohne canonical sind das für Google
  zwei Seiten mit gleichem Inhalt.

Die Sprungmarken der Bereiche (`#leistungen`, `#bauen`, `#ablauf`,
`#preise`, `#kontakt`) bleiben bewusst in der Adresse stehen. Genau
die machen einen Einseiter verlinkbar – ohne sie könnte man auf
LinkedIn nicht auf den Preis-Abschnitt zeigen.

**Nebenwirkung:** Vom Impressum, Datenschutz oder `/check` führt
„Startseite“ jetzt auf den Ordner. Beim Doppelklicken im Finder
(`file://`) zeigt der Browser dann eine Ordnerliste statt der Seite.
Zum Anschauen also den kleinen Webserver nehmen, siehe unten.

## Nicht mehr nur ein Einseiter

Vom 16. bis zum 18.12.2026 gab es eine Übersichtsseite `/leistungen/`
mit elf Karten. Ihre Aufgabe übernimmt seither die Leistungssektion
auf der Startseite (`/#expertise`); unter `/leistungen/`
steht nur noch eine Weiterleitung, weil die Adresse in der Sitemap
stand und indexiert ist. Die Brotkrume auf den Leistungsseiten und der
Fußzeilen-Eintrag „Leistungen“ zeigen jetzt dorthin.
Am 16.12.2026 kamen `/ueber/` und `/kontakt/` dazu: Feyza wollte, dass
kein Menüpunkt mehr auf die Startseite zurückspringt, so wie bei
pinienmedia.de. Die Personenkarte und das dunkle Band („Automatisch
finde ich nicht alles“) sind damals nach `/ueber/` gewandert, auf der
Startseite blieb ein Anreißer mit Link.

**Am 22.12.2026 ist auch der Anreißer gefallen.** Die Startseite trägt
jetzt vier Abschnitte: Kopfbereich, Leistungen, Ablauf, Fragen, dazu
die Kontakttafel als Abschluss. `/ueber/` hängt seither am Menü
(Spalte „Unternehmen“) und an der Fußzeile – nicht mehr an der
Startseite.

Zwei Dinge sind damit nebenbei erledigt: Der „Weiter“-Hinweis unten im
Kopfbereich zeigt jetzt auf `#expertise` statt auf `#ueber`, und der
Knopf „Mehr über uns“, auf dem die Marke beim Scrollen lag, gibt es
nicht mehr.

Eigene Ordner pro Bereich gab es schon einmal, am 23.11.2026 einen Tag
lang (`/pruefen/`, `/bauen/`, `/ablauf/`, `/preise/`, `/kontakt/`) –
damals wollte Feyza den Einseiter zurück, der Umbau ging komplett raus
(Commit af93dc5 und seine Rücknahme).

Die Warnungen von damals gelten weiter. Beim Bau von `/leistungen/`
sind genau zwei davon eingetreten:

- **Alle Verweise sind relativ.** Auf der Startseite `check/`,
  `impressum.html`; auf `/check/` dann `../impressum.html`. In einem
  tieferen Ordner bricht das – deshalb brauchte der Umbau absolute
  Pfade, und damit war `index.html` nicht mehr per Doppelklick
  anzusehen, sondern nur noch über einen lokalen Webserver.
- **Die Überschriftenstufen hängen an der Seitenstruktur.** Im
  Einseiter ist genau eine `h1` auf der Seite und jeder Bereich
  eine `h2`. Wird ein Bereich zur eigenen Seite, muss seine
  Überschrift zur `h1` werden und alles darunter eine Stufe
  aufrücken – sonst fängt die Seite bei `h2` an. Das ist WCAG 1.3.1.
- **Die CSS-Auswahl nennt Stufen beim Namen** (`.kopfzeile h2`,
  `.leistung h3`). Nach einer Verschiebung greift sie nicht mehr;
  im Umbau stand dort `:is(h1,h2)` und so weiter. Für `/leistungen/`
  heißt die Regel deshalb jetzt `.kopfzeile h1, .kopfzeile h2`.

Nichts davon ist unlösbar, aber es ist mehr als Dateien verschieben.

## Je Leistung eine Seite

Seit dem 16.12.2026 hat jede Leistung eine eigene Adresse – so wie bei
pinienmedia.de und so, wie es das Konzept-PDF vorschlug. `/leistungen/`
ist nur noch die Übersicht: elf Karten in drei Gruppen, jede verlinkt
auf ihre Seite.

Die zehn Leistungsseiten sind **erzeugt, nicht von Hand geschrieben**.
Inhalt und Gerüst stehen getrennt:

- `bauskripte/dienste.py` – die Texte, ein Eintrag je Leistung
- `bauskripte/nav.py` – das Menü im Kopf, aus einem Präfix gebaut
- `bauskripte/bauen.py` / `bauen2.py` – setzt beides zu Seiten zusammen

Wer eine Leistung ändern will, ändert die Tabelle und lässt neu bauen –
Änderungen direkt in den HTML-Dateien sind beim nächsten Lauf weg. Das
ist mir beim Bauen prompt passiert: Die Beschreibungen im `<head>`
standen zuerst von Hand in den Dateien und waren nach dem nächsten
Durchlauf wieder überschrieben. Sie stehen jetzt als eigene Tabelle
`BESCHREIBUNG` in `dienste.py`.

### /webdesign/ ist die Ausnahme

Feyza wollte am 16.12.2026, dass Webdesign, Kurzcheck, Barrierefreiheit
und Umsetzung **unter einer Adresse** stehen. `/webdesign/` hat deshalb
als einzige Leistungsseite vier Abschnitte: Der erste trägt die `h1`,
die drei übrigen sind `h2` mit Sprungmarke (`#kurzcheck`,
`#barrierefreiheit`, `#umsetzung`). Gebaut wird das aus `WEBDESIGN` in
`dienste.py`, nicht aus `DIENSTE`.

`/barrierefreiheit/` und `/umsetzung/` waren ein paar Stunden lang
eigene Seiten. Sie sind jetzt **Weiterleitungen** – canonical auf die
Sprungmarke, `noindex, follow`, `meta refresh` mit Zeit 0 und ein
sichtbarer Link darunter. Die Zeit 0 ist nach WCAG 2.2.1 ausdrücklich
erlaubt; verboten wären nur Verzögerungen zwischen 1 und 20 Sekunden.
Löschen wäre einfacher gewesen, hätte aber vorhandene Verweise und
Google-Treffer ins Leere laufen lassen.

**Jede Inhaltsseite endet mit derselben Kontakttafel** („Reden wir über
Ihre Website“). Drei Ausnahmen: `/kontakt/` (wäre ein Verweis auf sich
selbst), die Startseite (hat ihre eigene Tafel mit der Mailto-Adresse)
und die beiden Rechtsseiten – ein Verkaufsaufruf unter Impressum und
Datenschutzerklärung ist fehl am Platz. Gesteuert über `OHNE_TAFEL` in
`bauskripte/bauen2.py`.

## Das Kachelraster der Leistungen

Sechs Kacheln, drei Spalten mal zwei Reihen, über die ganze Bahn.
Überschrift und Einstieg stehen darüber, nicht daneben. Vorbild:
dribbble.com/shots/27773906.

**Die klebende Spalte links ist am 18.12.2026 gefallen.** Sie kostete
ein Drittel der Breite; die Kacheln daneben wurden dadurch so schmal,
dass auf einem 1366er Laptop die zweite Reihe nicht mehr ins Bild
passte. Dazu kam, dass der Weg, den sie klebte, ohnehin kurz war: Seit
der Kurzcheck als sechste Kachel im Raster steht statt als Kasten
links, waren es gemessene 403 px. Der Ablauf weiter unten behält seine
Leiste (`.leiste` / `.leiste__fest`, 544 px Weg) – dort läuft eine
Liste durch, kein Raster, und der Zähler daneben braucht den Platz.

**Hochformat, nicht flache Streifen.** `aspect-ratio: 4/5`, ab 80 rem
Breite `5/6`; `min-height: 21.25rem` fängt den Fall ab, dass eine
Kachel sehr schmal wird – dann wäre sie sonst auch sehr niedrig.
Gemessen: 343×411 bei 1366×768, 1440×900, 1600×1000 und 1920×1080;
470×588 bei 1024×768. Alle Kacheln einer Reihe sind auf den Pixel
gleich hoch, weil das Raster die Zeilen angleicht
(`grid-auto-rows:1fr`) und sie sich darin strecken.

Kein `height:100%` auf der Kachel – das hätte das Seitenverhältnis
überstimmt. Drei Spalten ab 68 rem, zwei ab 46 rem, darunter eine. In
einer Spalte fällt das Verhältnis weg: Die Kachel ist dann so breit wie
die Bahn, und 4:5 davon wäre über 60 rem hoch – man scrollte an einer
einzigen vorbei. Dort steht stattdessen `min-height: 22rem`. (Eine
`max-height` wäre falsch gewesen: Das Verhältnis zieht dann die Breite
mit herunter, und die Kachel steht schmal in der Bahn. Gemessen, dann
geändert.)

**Zwei Reihen passen auf einem 1366×768-Laptop nicht mehr in ein
Fenster** – 846 px Raster gegen 681 px Fensterhöhe. Eine frühere
Fassung machte die Kacheln auf flachen Fenstern quadratisch, damit es
aufgeht. Mit dem Hochformat ist das nicht zu haben; die Form geht vor,
gescrollt wird ohnehin.

`#expertise` trägt `scroll-margin-top:1.5rem`. Das kommt zu den 5,5 rem
`scroll-padding-top` hinzu – **zusammen 7 rem**, und das ist der Wert,
der zählt. Die beiden addieren sich; schriebe man hier noch einmal
7 rem hin, wären es 12,5 und die Überschrift stünde in der Luft. Dazu 2,5 rem mehr
Polsterung oben als in den übrigen Abschnitten
(`.abschnitt--kacheln`), damit die schwebende Kapsel nicht auf der
Überschrift liegt. Nachgemessen beim Sprung auf den Anker: Überschrift
bei 320 px, Kapsel endet bei 59 px.

**Die Ziffer ist eine Glas-Pille**, oben links, daneben rechts ein
Pfeil nach außen. Beide tragen `aria-hidden`: Das `<ol>` zählt schon,
und zweimal „Webdesign, Link" wäre nur Lärm. Der `backdrop-filter`
zeichnet den Grund hinter der Pille weich; wer ihn nicht kann, behält
die deckende Fläche – der Kontrast hängt an ihr, nicht an der
Unschärfe.

**Die Kacheln.** Zwei Fotos, sechs Flächen. Feyza hat am 18.12.2026
zwei Texturen mitgebracht – ein körniges Flieder (A) und einen weichen
grauen Wirbel (B) – und wollte sie statt der gerechneten Wellen sehen.
Die Wellen und ihr Generator sind damit gelöscht; sie liegen in der
Git-Geschichte.
Beide liegen in `img/` als WebP und als JPEG:

| | Datei | WebP | JPEG |
|---|---|---|---|
| A | `textur-a` | 20 KB | 61 KB |
| B | `textur-b` | 4 KB | 13 KB |

**Herkunft und Lizenz sind ungeklärt.** Die Dateien kamen als ZIP mit
EPS und JPG und SEO-Ordnernamen – das Format einer Stockseite. Eine
Lizenzdatei lag nicht dabei. Für die drei selbst gerechneten Flächen
(Sternenhimmel, Bandverlauf, früher das Linienmuster) war genau das der
Grund, sie zu rechnen: Was aus einem Stockpaket kommt, hängt an einer
Lizenz, und niemand kann später nachsehen, an welcher. Wer diese beiden
Bilder behalten will, sollte den Lizenznachweis zu den Dateien legen.

**Getönt wird mit `multiply`, und die Textur wird vorher gespreizt.**
Beide Bilder liegen fast bei Weiß: Ihr Helligkeitsunterschied beträgt
kaum ein Achtel. Multipliziert man sie so, wie sie sind, in eine dunkle
Tönung, bleibt von der Struktur nichts übrig – die Kachel sieht aus wie
ein Verlauf, und genau das sollte sie nicht. In der ersten Fassung mit
drei Spalten war das deutlich zu sehen.

Deshalb zwei Lagen statt einer: Die Tönung trägt `.kachel__bild`, die
Textur liegt in deren `::after` und multipliziert sich hinein. Nur so
liegt der Filter auf der Textur allein – läge er auf der fertigen Lage,
spreizte er das Ergebnis mitsamt der Tönung.

    filter: brightness(.61) contrast(5) brightness(.95);

Die drei sind zusammen eine Gerade: Sie bilden 0,88 bis 1,0 auf 0,65
bis 0,95 ab. Ein bloßes `contrast()` kann das nicht, weil es um 0,5
dreht und alles Helle sofort auf Weiß klemmt; erst das Abdunkeln davor
holt die Werte in die Mitte, und das Aufhellen danach schiebt sie
zurück. Aus einem Achtel Unterschied werden so knapp drei Zehntel.

**Zwei Schleier, nicht einer.** Der große hängt an der Kachel und
dunkelt von unten ab. Wie hoch der Text darin reicht, weiß er nicht –
beim Kurzcheck mit drei Textblöcken stand Weiß dadurch bei 2,9:1 und
die mintfarbene Beschriftung bei 2,2:1. Der zweite hängt am Textblock
selbst (`.kachel__fuss::before`), greift über dessen Kanten hinaus und
verläuft erst im Überhang ins Nichts:

    background: linear-gradient(to top,
      rgba(9,6,15,.78) 0,
      rgba(9,6,15,.76) calc(100% - 3rem),
      rgba(9,6,15,0) 100%);

`calc()` und nicht 78 %: Ein Prozentwert hängt an der Höhe des Blocks,
und die ist bei zwei Zeilen eine andere als bei fünf. So bleibt die
Textur oben sichtbar, und unter dem Text ist es dunkel genug – egal,
wie viele Zeilen jemand später dazuschreibt.

Die Abwechslung kommt aus drei Stellschrauben, nicht aus sechs Dateien:

| | Kachel | Textur | Kniff | Schleier |
|---|---|---|---|---|
| 01 | Webdesign | A | – | unten |
| 02 | Barrierefreiheit | B | `scaleX(-1)` | unten |
| 03 | App-Entwicklung | A | `rotate(180deg)` | unten, dazu feiner Mintrand |
| 04 | KI & Automatisierung | B | Ausschnitt | von links |
| 05 | Social Media | A | `scaleX(-1)` | unten |
| 06 | Kurzcheck | B | `rotate(180deg)` | unten, Akzentrahmen |

Das Bild liegt als eigene Lage unter dem Schleier – läge beides auf
derselben, würde der Schleier mitgedreht. Beide tragen `aria-hidden`:
Sie sind Fläche, kein Inhalt. Die Ziffer steht im Fluss, nicht absolut;
`justify-content: space-between` schiebt sie und den Textblock
auseinander, und die Polsterung gilt für beide gleich.

**WebP mit echtem Rückfall.** Seit dem 22.12.2026 liegen die Texturen
als `<picture>` in der Kachel, nicht mehr als `background-image`: Der
Browser wählt WebP oder JPEG selbst (`type` am `<source>`), und alle
sechs Bilder laden `lazy` – sie stehen unter dem Kopfbereich und werden
beim ersten Blick nicht gebraucht. Nachgemessen: 6 Bilder, 6× `lazy`,
6× WebP ausgeliefert.

**Die wandernde Negativmaske.** Ein Kreis folgt dem Zeiger über das
ganze Raster, und was darunter liegt, kehrt sich um: Aus dem violetten
Grund wird ein heller, aus dem petrolfarbenen ein rotbrauner. Vorbild
ist eine Bildschirmaufnahme von agentur-pacemaker.de, die Feyza am
22.12.2026 geschickt hat – dort färbt sich die Kachel unter dem Zeiger
ein.

`mix-blend-mode: difference` mit weißem Kern rechnet `|Grund − Weiß|`,
also den umgekehrten Grund. Der Kern deckt bis 55 Prozent voll, erst
danach fällt er weich ab: Die Umkehrung in der Mitte ist vollständig,
der Rand trotzdem weich. Ein bloßer Lichtkreis war die erste Fassung –
Feyza wollte einen echten Wechsel, keinen Schimmer.

Der Kniff steckt in `js/kacheln.js`: `--mx`/`--my` werden **je Kachel
einzeln** gesetzt, in Pixeln und relativ zu dieser Kachel. Die Werte
dürfen außerhalb liegen – dann ist von dem Kreis dort nur der Rand zu
sehen, und er läuft über die Fugen hinweg weiter, statt in jeder Kachel
neu anzufangen. Genau das macht aus sechs Kreisen einen.

Die Maße der Kacheln werden nicht bei jeder Bewegung neu gelesen –
`getBoundingClientRect` zwänge den Browser sonst sechsmal je Bild zum
Nachrechnen. Scrollen und Größenänderung setzen nur ein Fähnchen;
gemessen wird erst im nächsten Bild, und nur wenn der Zeiger überhaupt
im Raster ist. So liegt im Scroll-Handler keine einzige Layout-Abfrage.
Alle fünf Zuhörer sind `passive`, wo sie es sein können, und hängen an
Elementen, die so lange leben wie die Seite.

**Die Maske liegt über der Textur, aber unter dem Leseschleier.** Damit
kehrt sich die Fläche um, nicht die Schrift: Der Kontrast hängt weiter
allein am Schleier und nicht daran, wo der Zeiger gerade steht. Im
Kopfbereich lag dieselbe Maske über dem Text – das wollte Feyza am
18.12.2026 ausdrücklich nicht. Nachgemessen mit der Maske genau auf dem
Textblock, also im schlimmsten Fall: schlechtester Wert **12,50:1**.

Drei Bedingungen, unter denen das Licht gar nicht erst anspringt –
dieselben wie im Kopfbereich: `prefers-reduced-motion`, kein feiner
Zeiger, kein JavaScript. Dazu `:root.ruhe`, das auch das Anheben beim
Zeigen abschaltet.

Textur A trägt starkes Filmkorn. Das überlebt die Verkleinerung auf
Kachelgröße ohnehin nicht, kostete beim Komprimieren aber das Siebenfache
– 150 KB statt 20. Deshalb wird sie vor dem Speichern um 0,6 px
weichgezeichnet; das Korn kommt im CSS als 180-px-Kachel zurück, wo es
nichts kostet. Unter 48 rem fällt diese Lage weg.

Gemessen mit verstecktem Text, jede Pixelzeile einzeln, die Pille der
Ziffer dabei ausgespart (ihr heller Rand ist keine Schrift):

| | Titel | Zeile | Ziffer | Beschriftung |
|---|---|---|---|---|
| 01 Webdesign | 19,43:1 | 19,48:1 | 18,48:1 | – |
| 02 Barrierefreiheit | 19,03:1 | 19,18:1 | 10,21:1 | – |
| 03 App-Entwicklung | 19,49:1 | 19,61:1 | 15,72:1 | – |
| 04 KI & Automatisierung | 18,87:1 | 19,02:1 | 19,45:1 | – |
| 05 Social Media | 19,46:1 | 19,45:1 | 14,05:1 | – |
| 06 Kurzcheck | 19,17:1 | 19,28:1 | 11,70:1 | 14,14:1 |

Der Verweis überzieht die ganze Kachel (WCAG 2.5.8), der Fokusrahmen
legt sich um die Kachel, nicht um das Wort. Bewegt wird nichts außer
einem Anheben beim Zeigen, und das fällt bei `prefers-reduced-motion`
ganz weg – nicht nur sein Übergang, sonst wäre es ein Sprung.

**Keine Markierung der sichtbaren Kachel.** Bis zum 18.12.2026 trug
`js/leiste.js` auch das Raster: Die Kachel an der Mittellinie bekam
eine mintfarbene Ziffer. Mit drei Kacheln nebeneinander liegen dort
immer drei gleichzeitig, und markiert würde die letzte davon – also
immer die rechte. Eine Markierung, die etwas Beliebiges behauptet, ist
schlechter als keine; sie ist raus. Beim Ablauf, wo die Schritte
untereinander stehen, bleibt sie.

Vorher standen an dieser Stelle acht Zeilen zum Aufklappen, davor ein
anderes Kachelraster. Das Auf- und Zuklappen änderte die Höhe der Seite unter
dem Finger – genau darüber kam die Beschwerde. Mit den Karten klappt
nichts mehr. Dabei sind rund 150 Zeilen totes CSS weggefallen, darunter
die letzte Verwendung des Linienmusters.

**Das Linienmuster ist weg, und zwar für immer.** Feyza hat es am
17.12.2026 aus dem Kopfbereich genommen, mit der Ansage, es nicht wieder
zu verwenden. Mit der Kachelwand ist am 18.12. die letzte Verwendung
gefallen; `img/linienmuster.svg` (86 KB) und `bauskripte/muster.py` sind
gelöscht. Wer es wiederhaben will, holt es aus der Geschichte – und
fragt vorher nach.

## Die Fragen

Acht Fragen am Ende der Startseite, neben derselben klebenden Leiste
wie der Ablauf darüber – dritte Verwendung desselben Musters.

**Ohne JavaScript steht jede Antwort offen da:** eine Überschrift, ein
Text, fertig lesbar. Erst `js/fragen.js` macht aus der Überschrift
einen Knopf und klappt die Antworten zu. Im HTML steht deshalb kein
`<button>` – einer, der ohne Skript nichts tut, wäre schlimmer als
keiner. Dieselbe Reihenfolge wie überall sonst auf dieser Seite: Der
lesbare Zustand steht in der Grundregel, nicht im Skript.

**Die Überschrift bleibt eine Überschrift.** Der Knopf wird *in* die
`h3` gesetzt, nicht an ihre Stelle – sonst verschwänden acht
Sprungmarken aus der Überschriftenliste, mit der Screenreader-Nutzer
eine Seite überfliegen. Erst das Skript setzt auch `role="region"` und
`aria-labelledby` auf das Fach: Ohne Skript gibt es dort keinen
aufklappbaren Bereich, sondern einen Absatz.

**Jede Frage klappt für sich.** Es wäre leicht, beim Öffnen die vorige
zu schließen – aber dann wandert der Boden unter dem Finger, und genau
darüber kam schon einmal eine Beschwerde. Gemessen: Die Seite wächst
von 5987 auf 6189 auf 6390 px und schrumpft beim Schließen wieder auf
6189. Nur was man anfasst, bewegt sich.

Zugeklappt misst das Fach **0 px**. Erst stand die Polsterung am Inhalt
– dann blieben 21 px unter jeder geschlossenen Zeile stehen, eine Lücke
ohne Grund. Jetzt hängt sie am Fach und läuft mit auf 0. Aufgeklappt
sind es 202 px. `visibility` nimmt die Verweise in geschlossenen
Antworten aus dem Tabulatorlauf; nachgemessen: null erreichbare
Verweise hinter zugeklappten Fragen.

Gerechnete Kontraste: Frage 14,0:1 (hell) und 15,8:1 (dunkel), Antwort
6,3:1 und 8,3:1, der Kreis um das Pluszeichen 3,45:1 und 3,29:1 – über
den 3:1 aus WCAG 1.4.11 für die Umrisse von Bedienelementen. Das
Zeichen selbst ist Zierde; `aria-expanded` am Knopf sagt dasselbe, und
zwar für alle.

**Der Text ist ein Entwurf und von Feyza nicht geprüft.** Besonders die
Frage zum BFSG: Das Datum (28. Juni 2025) stimmt, die Einordnung ist
bewusst vorsichtig gehalten und verweist auf eine Anwaltskanzlei.
Nichts darin darf wie eine Rechtsauskunft klingen. Die Antworten stehen
als Tabelle `FRAGEN` in `bauskripte/start.py`.

Zwei Dinge, die seit Tagen nirgends mehr standen, haben hier ein
Zuhause gefunden: die **Abgrenzung** („Was bekommen wir bei euch
*nicht*?" – keine Branding-Workshops, keine Google-Anzeigen, keine
Overlay-Knöpfe) und der Hinweis **„keine Rechtsberatung"** an der
Stelle, an der jemand ihn wirklich braucht.

## Der Kopfbereich

Einspaltig, mittig, grosse Schrift: `clamp(2.75rem, 6.5vw, 5.5rem)`,
Zeilenhöhe 1,02. Gemessen: 88 px ab 1440 Breite, 44 px bei 500. Darunter
ein kurzer Untertitel und zwei Aufrufe – „Jetzt starten" auf `/kontakt/`
und „Kurzcheck starten" auf `/barrierefreiheit/#kurzcheck`.

**Keine Rechtecke mehr.** Vom 16. bis zum 18.12.2026 standen rechts
neben dem Satz vier Karten als aufgefächerter Stapel (`.buendel`). Sie
sind weg, mit ihnen rund 110 Zeilen CSS. Am 14.12. war der Kopfbereich
schon einmal einspaltig und mittig – diesmal deutlich grösser.

Gebaut wird der ganze Block aus `bauskripte/hero.py`. Die Tafel füllt
das Fenster (`100dvh`), oben 7 bis 8,5 rem Polsterung, damit die
schwebende Kapsel nicht auf der ersten Zeile liegt.

### Die Videolage

Die bewegte Maske kommt als Video. **`bauskripte/hero.py` setzt das
`<video>` nur dann ein, wenn die Datei auch im Verzeichnis liegt:**

    img/hero-maske.webm     bevorzugt, kleiner
    img/hero-maske.mp4      Rückfall für Safari ohne WebM
    img/hero-maske.jpg      Standbild für poster=

Fehlt sie, steht im HTML kein `<video>`. Ein Element, dessen Quelle 404
liefert, schickt bei jedem Aufruf eine Anfrage ins Leere und schreibt
einen Fehler in die Konsole – für eine Zierde, die niemand sieht. Ohne
Video trägt der Verlauf darunter die Fläche allein; er war vorher schon
da und bleibt. Nach dem Einlegen der Datei das Skript nochmal laufen
lassen.

`mix-blend-mode: screen`, nicht volle Deckung: Das Video ist eine Maske
auf Schwarz, kein Bild. Screen lässt Schwarz durch und addiert nur das
Helle – so legt sich die Maske auf den Verlauf, statt ihn zuzudecken.
**Wer das Video exportiert, braucht deshalb schwarzen Grund, nicht
transparenten.**

**Bewegung lässt sich abbestellen.** Bei `prefers-reduced-motion`
verschwindet die Lage ganz. Dazu hängt sie am selben Schalter wie die
übrigen Animationen (`:root.ruhe`, siehe „Bewegung anhalten"): CSS
blendet aus, `js/leuchten.js` ruft zusätzlich `pause()` – `display:none`
allein beendet in manchen Browsern das Dekodieren nicht, und ein Film,
der unsichtbar weiterläuft, kostet Strom und erfüllt WCAG 2.2.2 nicht.

**Der Leseschleier liegt über allem Bewegten und unter dem Text.** Ohne
ihn hinge der Kontrast der Überschrift davon ab, wo die Maske gerade
steht, und das ist keine Zusage, die man geben kann. Gemessen mit
verstecktem Text, jede Pixelzeile: Überschrift **16,61:1**, zweite
Zeile in hellem Flieder **12,43:1**, Untertitel **12,76:1**, Augenbraue
**17,24:1**.

## Kopf, Kapsel und Menü

Der Kopf hat drei Plätze: die Marke links, eine schwebende Kapsel in der
Mitte, der Aufruf „Website prüfen lassen" rechts. In der Kapsel stehen
der Menüknopf, ein Umschalter für hell und dunkel und der Scrollstand in
Prozent. Vorbild ist agentur-pacemaker.de.

**Kein Balken hinter dem Kopf, auf keiner Seite.** Weder Fläche noch
Strich darunter. Auf der Startseite war das seit dem 17.12.2026 so;
seit dem 19.12. gilt es überall. An den Farben ändert sich dabei
nichts: `.kopf` trug `background: var(--grund)`, und das ist dieselbe
Farbe wie der Seitengrund – weg ist nur die Haarlinie.

Dazu gehört zwingend, dass der Kopf auf den Unterseiten **nicht mehr
klebt**. Durchsichtig und klebend zugleich ginge nicht: Dort steht
dunkler Text auf hellem Grund, und die Zeilen liefen beim Scrollen
unsichtbar hinter der Marke durch. Jetzt scrollt der Kopf einfach mit
weg.

**Dafür klebt die Kapsel allein.** Der Menüknopf soll von jeder Stelle
einer langen Seite erreichbar bleiben – also bleibt genau das Stück
stehen, das eine eigene Fläche mitbringt. Marke und Aufruf sind Text
ohne Hintergrund; klebten sie mit, lägen sie beim Scrollen auf fremden
Zeilen. Gemessen: Die Kapsel steht nach 900 px Scrollen weiter bei
`top: 10`, der Kopf ist bei `−900`.

Die Regel steht bewusst **ohne** `z-index`. Die Kapsel liegt damit im
Stapel des Kopfes an derselben Stelle wie vorher: über dem Seiteninhalt
(der Kopf trägt 40), aber unter der Menüfläche (1 im selben Kontext,
schlägt `auto`). Mit eigenem `z-index` stünde sie auf dem offenen Menü.
Nachgemessen: Bei offenem Menü liegt an der Stelle der Kapsel das Menü
vorn.

Und: `.js-menue` sitzt auf `<html>`, nicht in `<body>`. Die erste
Fassung schrieb `body … .js-menue .pille` und fand nichts – die Kapsel
blieb `static`. Gemessen, dann umgedreht.

**Die drei Plätze im Kopf sind fest benannt** (`grid-column: 1/2/3`).
Die automatische Verteilung reichte nicht: Sobald die Kapsel aus dem
Fluss fällt – weil sie klebt oder weil ohne JavaScript `display:none`
gilt –, rutschte der Aufruf von rechts in die Mitte. Gemessen bei
`x=644` statt außen; seither stehen alle drei in ihrer Spalte.

Auf der Startseite bleibt der Kopf fest stehen: Dort liegt ein dunkler
Kopfbereich darunter, der Text beginnt erst darunter, und `kopf--fest`
schaltet die Farben um, sobald man an der Tafel vorbei ist.

Hinter dem Menüknopf liegt kein Klappfeld mehr, sondern eine
Vollbildfläche: **eine Spalte, zentriert, höchstens 34 rem breit.** Unter
der Überschrift „Leistungen“ stehen fünf Einträge mit Symbol, Namen und
kurzem Untertitel – Webdesign, Barrierefreiheit, App-Entwicklung, KI &
Automatisierung, Social Media. Darunter, durch einen Strich getrennt,
eine ruhige Zeile mit Über uns und Kontakt. Unten links der Aufruf,
unten rechts Impressum und Datenschutz, im selben Kanal wie die Liste.
Gebaut wird der ganze Kasten aus `bauskripte/nav.py` – wer einen Punkt
ändert, ändert ihn dort und lässt `bauen.py`, `bauen2.py` und `start.py`
laufen.

**Das Menü ist kein Verzeichnis der Website.** Es ist eine Auswahl: Wer
es öffnet, soll in einem Blick entscheiden können, nicht lesen müssen.
Fünf Seiten stehen deshalb nicht darin und sind trotzdem erreichbar –
jede mit eigener Adresse, jede in der `sitemap.xml`:

| Seite | hängt an |
|---|---|
| UX / UI, CMS, SEO, Hosting & Domain | Abschnitt „Dazu gehört“ auf `/webdesign/` |
| Kurzcheck, Umsetzung | Abschnitte `#kurzcheck` und `#umsetzung` auf `/barrierefreiheit/` |
| Texte und Bilder | Leistungsliste auf der Startseite |

Die Leistungsliste auf der Startseite führt weiterhin zu allen acht
Seiten; der Abschnitt „Dazu gehört“ zieht Titel und Zeile aus derselben
Tabelle `DIENSTE`, damit hier nichts doppelt gepflegt wird. Was im Menü
fehlt, fehlt im Menü – nicht auf der Website.

**Das Menü passt auf einen Bildschirm.** Alle Abstände darin hängen an
der Fenster*höhe* (`vh`), nicht an der Breite: Ab etwa 500 px Höhe
stehen Schließen-Knopf, Liste und Fuß vollständig da, ohne zu scrollen;
darüber wird es von allein luftiger. Unter 34 rem Höhe – ein liegendes
Telefon – fallen die Untertitel weg, der Name allein trägt den Verweis.
Die Fläche darf trotzdem scrollen: Auf einem sehr flachen Fenster wäre
sie sonst abgeschnitten statt nur eng. Keine Zeile trägt eine
„neu“-Pille: Sie veralten still und machen die Typografie unruhig.

**Die Fläche ist ein Dialog.** Das sind die Stellen, an denen so etwas
üblicherweise scheitert:

- `role="dialog"`, `aria-modal` und der Name werden **erst im Skript**
  gesetzt. Stünden sie im HTML, läge ohne JavaScript ein Dialog auf der
  Seite, den niemand schließen kann – und der Navigationsbereich wäre
  als Landmarke verschwunden. Deshalb umschließt ein `<div>` das `<nav>`:
  der Dialog ist der Kasten, die Navigation bleibt die Navigation.
- **Der Fokus bleibt drin.** Tab und Shift+Tab laufen im Kreis, Esc
  schließt, der Fokus kehrt zum Menüknopf zurück.
- `focus({preventScroll:true})` überall – sonst springt die Seite bei
  jedem Öffnen.
- **Solange das Menü offen ist, steigt der Kopf auf `z-index:90`.** Der
  Kasten liegt im Stapelkontext des Kopfes und käme aus eigener Kraft nie
  über das Einwilligungsbanner (70); das verdeckte sonst zwei Menüpunkte,
  während der Fokus im Menü festgehalten wird. Dauerhaft darf der Kopf
  nicht so hoch liegen, sonst verschwindet der Sprunglink (50) dahinter.

**Ohne JavaScript steht alles offen da.** Menüknopf, Umschalter und
Prozentzahl tragen `hidden` im HTML und werden erst vom Skript
freigeschaltet – ein Knopf, der nichts tut, eine Zahl, die ewig 0
behauptet, wären Bedienelemente, die lügen. Die Kapsel selbst bleibt
dann ganz weg (`.pille{display:none}`), und das Menü steht als
gewöhnliche Liste unter dem Kopf. Lang, aber vollständig.

**Das Thema.** Gespeichert wird nur eine ausdrückliche Wahl, unter
`allywerk-thema` im localStorage. Wer nichts anfasst, bekommt weiter das,
was das Betriebssystem sagt. Gesetzt wird es von vier Zeilen im `<head>`
– liefe das erst unten mit `navigation.js`, blitzte bei jedem
Seitenwechsel kurz das falsche Thema auf. Die Beschriftung des Knopfes
wechselt mit („Dunkles Thema einschalten" / „Helles Thema einschalten"),
das Sinnbild auch: Mond, solange es hell ist, Sonne, sobald es dunkel
ist.

**Der Scrollstand ist reine Anzeige** und trägt `aria-hidden`. Eine Zahl,
die sich bei jeder Scrollbewegung ändert, wäre im Screenreader nur Lärm
– dieselbe Überlegung wie beim Zähler der fünf Schritte.

Gemessen, mit verstecktem Text: Weiß auf der Menüfläche 17,9:1, die
Untertitel 9,6:1 (auch auf einer überfahrenen Zeile noch 7,5:1), der
Fokusrahmen 11,1:1. Weiß auf der Kapsel 12,5:1, ihr Umriss gegen den
Grund 12,0:1 im hellen und 3,3:1 im dunklen Thema.

## Eine Person, nicht zwei

Bis zum 22.11.2026 verkaufte die Seite „zwei Prüferinnen“. Allywerk ist
aber Feyzas eigenes Gewerbe, angemeldet als Einzelunternehmen; ihre
Freundin hat eine eigene Website. Alle Stellen, die zwei Menschen
behaupteten, sind entfernt: Seitenbeschreibung, Hero-Zeile, die
Überschrift „Zwei Menschen, ein Bericht“, die zweite Personenkarte, der
Ablaufschritt und der Paket-Stichpunkt. Die Fähigkeiten beider Karten
stehen jetzt in einer.

Die Klasse `offen` (orange gepunktet) markierte unfertige Stellen. Sie
wird zurzeit nirgends benutzt, die Regel steht aber weiter in
`css/stil.css` für den nächsten Entwurf.

Vom 22.11.2026 bis zum 16.12.2026 sprach die Seite durchgehend in der
Ich-Form. Seit dem 16.12.2026 spricht sie **Wir-Form** – Feyzas
Entscheidung, weil Allywerk als Agentur auftreten soll.

**Zwei Ausnahmen, mit Absicht:**

- **Impressum und Datenschutzerklärung bleiben in der Ich-Form.** Dort
  geht es darum, wer rechtlich verantwortlich ist und wer die Daten
  verarbeitet – das ist eine namentlich genannte natürliche Person.
  Das Impressum sagt außerdem weiter klar „Einzelunternehmen, nicht im
  Handelsregister eingetragen“.
- **Nichts, was nach Belegschaft klingt.** Kein „unser Team“, keine
  „Mitarbeiter“, keine Mengenangaben. Bei einem Einzelunternehmen kann
  so etwas als irreführend gelten (§ 5 UWG); reines „wir“ ist üblich
  und unkritisch, eine behauptete Größe nicht.

Die Personenkarte auf `/ueber/` steht deshalb in der dritten Person
(„Entwickelt selbst – das Prüfwerkzeug ist von ihr gebaut“), nicht in
der Ich-Form: Sie beschreibt eine Person innerhalb des „wir“.

Wer Text ergänzt, bleibt bei der Wir-Form – ein einzelnes „ich“ fällt
sofort auf.

## Zwei Angebote, nicht eins

Seit dem 22.11.2026 verkauft die Seite beides: **Prüfen** (Abschnitt
`#leistungen`) und **Bauen** (`#bauen`). Die Navigation heißt deshalb
„Prüfen · Bauen · Ablauf · Preise · Kontakt“.

Alle Preise stehen im Abschnitt `#preise`, in zwei Gruppen (`.preisgruppe`).
Die Prüf-Preise stammen von Merve (`~/Downloads/eser-digital-website`),
die Bau-Preise aus `~/Desktop/Allywerk-Preisliste.pages` vom 21.11.2026.
Die Paketnamen sind dort `h4`, weil die Gruppenüberschrift `h3` ist –
Reihenfolge der Überschriften geprüft, keine Sprünge.

**Umbauen ist nicht dasselbe wie neu bauen.** Bestehende Seiten
barrierefrei nachrüsten gehört nicht zum Angebot, neue Seiten schon.
Der Punkt unter „Was ich nicht mache“ sagt genau das – nicht
verwässern.

## Kurzcheck auf /barrierefreiheit/#kurzcheck

Acht Kernpunkte an einer fremden Startseite: Sprache, Titel, Beschreibung,
Alternativtexte, Überschriftenstruktur, Formularbeschriftungen,
Pflichtangaben, HTTPS. Ampel auf der Seite, PDF zum Mitnehmen, darunter
der Hinweis auf den Detail-Check für 149 €.

**Seit dem 18.12.2026 steht das Werkzeug nicht mehr unter `/check/`,
sondern im Abschnitt `#kurzcheck` auf `/barrierefreiheit/`** – im
Zusammenhang mit der Prüfung, für die es wirbt. Umgezogen ist das
Werkzeug selbst, nicht nur ein Verweis: Formular, Ampel, Befunde und das
PDF stehen dort, `js/kurzcheck.js` wird nur auf dieser einen Seite
geladen (`skripte=` in `bauen.py`). `/check/` bleibt als Weiterleitung
stehen.

**Die Weiterleitung ist kein echter 301.** GitHub Pages liefert nur
statische Dateien aus und kann keinen Statuscode senden. Was in
`check/index.html` steht, ist das Stärkste, was ohne eigenen Server
geht: `<link rel="canonical">` auf die neue Adresse, `noindex, follow`
für diese hier, `<meta http-equiv="refresh" content="0; url=…">` für den
Besucher und ein sichtbarer Link darunter, falls die Weiterleitung nicht
greift. Die Zeit 0 ist unbedenklich – WCAG 2.2.1 erlaubt sie
ausdrücklich, verboten wären nur Verzögerungen zwischen 1 und 20
Sekunden. Dieselbe Bauart wie bei `/leistungen/` und `/umsetzung/`.

**Warum ohne Browser auf dem Server.** Alle acht Punkte stehen im
Quelltext. Kontraste und Tastaturbedienung nicht – und genau die sind das
Verkaufsargument für den Detail-Check. Kein Chromium, keine Rechenlast,
Antwort in unter einer Sekunde.

**Warum trotzdem ein Dienst dazwischen.** Der Browser des Besuchers darf
fremde Seiten nicht abrufen, das verbietet CORS. `worker/kurzcheck.js`
ist ein Cloudflare Worker: eine Datei, kein Betriebssystem, kostenlos bis
100.000 Anfragen am Tag. Er speichert nichts.

**Läuft seit 24.11.2026** unter
`https://kurzcheck.shrill-wind-658d.workers.dev/`, eingetragen als
`DIENST` oben in `js/kurzcheck.js`. Wird die Adresse dort geleert, sagt
das Formular ehrlich, dass der Dienst nicht verbunden ist, und verweist
auf die E-Mail-Adresse.

**Ändern:** Cloudflare → Workers und Pages → `kurzcheck` → Code
bearbeiten. Die Datei `worker/kurzcheck.js` im Repo ist die Quelle –
beides zusammen ändern, sonst laufen sie auseinander.

An der Live-Seite gemessen: Ergebnis nach 1,7 Sekunden, PDF 8,5 KB,
axe ohne Verstoß. Fehlerfälle geprüft – nicht erreichbare Seite,
private Adresse, Unsinn im Feld und eine Adresse ohne HTML geben alle
einen verständlichen deutschen Satz.

**Lokal lässt sich der Kurzcheck nicht testen.** Der Worker nimmt nur
Anfragen von `https://allywerk.de` an, eine Testseite auf `127.0.0.1`
prallt an CORS ab. Das ist Absicht. Zum Entwickeln einen zweiten Worker
anlegen oder `ERLAUBT` dort vorübergehend erweitern.

- Private Adressbereiche sind gesperrt (`127.`, `10.`, `192.168.`,
  `172.16–31.`, `localhost`). Cloudflare routet dorthin ohnehin nicht,
  aber darauf allein sollte man sich nicht verlassen.
- `ERLAUBT` im Worker führt die Adressen, von denen Anfragen angenommen
  werden. Bei einem Domainwechsel mitziehen.
- Das PDF entsteht im Browser des Besuchers. **jsPDF liegt in
  `js/fremd/`**, nicht bei einem CDN – sonst stimmte die Zusage in der
  Datenschutzerklärung nicht mehr. Geladen wird es erst beim Klick,
  420 KB holt man nicht auf Verdacht.
- **jsPDF kann Umlaute.** Die Standardschriften rechnen nach WinAnsi um;
  ä, ö, ü, ß, §, €, Gedankenstrich und deutsche Anführungszeichen kommen
  sauber an, an Version 4.2.1 nachgemessen. Eine Umschrift nach „ae/oe/ue“
  ist unnötig und sieht auf einem Kundendokument billig aus. `abspecken()`
  entfernt nur, was WinAnsi wirklich nicht kennt.

## Statistik: Google Tag Manager, nur mit Einwilligung

Container `GTM-THVG4P38`, geladen von `js/statistik.js`.

**Der Container darf nicht fest im `<head>` stehen.** Genau so stand er vom
22. bis 23.11.2026 auf der Live-Seite und hat ungefragt zwei Cookies
gesetzt – gemessen an `allywerk.de`: zwei Anfragen an
`googletagmanager.com` und `region1.google-analytics.com`, dazu die
Cookies `_ga` und `_ga_SQ1DGKBGX5`. Gleichzeitig stand in der
Datenschutzerklärung „keine Cookies". Das ist genau der Befund, für den
Feyza Kunden prüft, und nach § 25 TDDDG braucht es die Einwilligung
**vor** dem Zugriff aufs Endgerät.

Jetzt lädt `gtm.js` erst nach einem Klick auf „Erlauben“. Wie es gebaut ist:

- **Ohne Einwilligung passiert nichts.** Kein Skript, kein Cookie, keine
  Verbindung. Geprüft, indem der Test jede Netzwerkanfrage und jeden
  Cookie mitschreibt – beim ersten Besuch und nach einem Nein: null.
- Ablehnen und Erlauben sind **gleich groß und stehen nebeneinander**
  (je 159 × 50 px gemessen). Ablehnen muss so leicht sein wie Zustimmen.
- Die Entscheidung steht in `localStorage` unter `allywerk-statistik`.
  Nach einem Nein wird nicht erneut gefragt.
- **Widerruf** über „Statistik-Einstellung ändern“ in der Fußzeile. Der
  Knopf erscheint erst, wenn eine Entscheidung vorliegt, und holt das
  Banner zurück – ein Widerruf muss so einfach sein wie die Erteilung.
- Das Banner steht im HTML **direkt nach dem Sprunglink**, also nach zwei
  Tabs erreichbar. Angezeigt wird es unten. Am Dokumentende müssten
  Tastaturnutzer erst die ganze Seite durchtabben.
- Kein `h2` im Banner – es steht vor dem `h1` und würde die
  Überschriftenfolge zerreißen. `aria-labelledby` zeigt auf ein `<p>`.
- **Das Banner klebt unten fest und nimmt dem Inhalt keinen Platz weg.**
  Deshalb setzt das Skript `padding-bottom` am `body` auf die Höhe des
  Banners – sonst verdeckt es das Ende jeder Seite. Auf der Prüfseite
  verdeckte es das Ergebnis.
- `GTM_ID` leeren schaltet alles ab: kein Banner, kein Skript.

**Wer Tags im GTM ergänzt, prüft die Datenschutzerklärung mit.** Abschnitt 5
nennt die Cookies beim Namen. Kommt ein Dienst dazu, muss er dort stehen.

Zwei Fallen, die beim Bauen zugeschnappt sind:

- **`[hidden]` wirkt nicht, wenn irgendwo ein `display` dafür steht.**
  `.statistik{display:flex}` hat den Browser-Standard überstimmt, das
  Banner war immer sichtbar. Deshalb steht jetzt
  `[hidden]{display:none!important}` ganz oben in `stil.css`.
- **`.knopf` setzte keinen Hintergrund.** An `<a>` egal, an `<button>`
  scheint der graue Browser-Standard `buttonface` durch: im Dunkelmodus
  heller Text auf Hellgrau, 1,01:1. Die Klasse hat jetzt
  `background:transparent`.

## Google Search Console

Angebunden über eine **Domain-Property** (DNS-TXT-Eintrag bei IONOS), nicht
über ein Skript auf der Seite. Deshalb keine Cookies, kein Einwilligungsbanner
und keine Änderung an der Datenschutzerklärung – die fünf Zusagen in
Abschnitt 2 bleiben wahr.

Die Search Console braucht **kein Skript auf der Seite** – daran ändert
auch der Tag Manager nichts. Sie läuft weiter über den DNS-Eintrag.

Impressum und Datenschutzerklärung tragen `noindex`. In der Search Console
tauchen sie deshalb unter „Durch noindex ausgeschlossen“ auf – das ist kein
Fehler.

## Noch offen

- LinkedIn-Profil verlinken
- Steuerliche Behandlung der Preise mit der Steuerberatung klären
- Die Gestaltungs-Punktzahl in dieser Liste stand auf 19, im Prüfwerkzeug
  sind es 21 (am 13.12.2026 in den Listen `WEB`, `DESIGN` und `GESTALTUNG`
  ausgezählt: 45, 15 und 21). Der Gestaltungs-Check steht nicht mehr auf
  der Seite, die Zahl also nirgends sichtbar.
- Die Überschrift im Hero („Ein Werkzeug findet einen Teil. Den Rest
  finde ich.“) spricht nur vom Prüfen. Seit es zwei Angebote gibt,
  passt sie nur noch halb.
- Die Leistungs-Karte nennt „45 Punkte“ (die `WEB`-Liste des Prüfwerkzeugs),
  die Preis-Karte „rund 100 Einzelprüfungen“. Beides beschreibt denselben
  Detail-Check, zählt aber Verschiedenes: Listenpunkte gegen Prüfvorgänge
  über sechs Seiten. Alle drei Prüflisten zusammen ergeben 81 Punkte, die
  100 ist also durch keine Liste gedeckt. Steht an vier Stellen:
  `index.html`, `check/index.html`, `js/kurzcheck.js` und in der Preisliste.
- Der Gestaltungs-Check ist am 22.11.2026 von der Seite genommen
  worden, Karte und Preis. Im Prüfwerkzeug gibt es ihn weiter als
  eigene Prüfart – dort steht er unverändert.
- Der kostenlose Kurzcheck war am 30.09.2026 bewusst abgeschafft
  worden (siehe CLAUDE.md im Hauptprojekt). Mit Merves Preisen ist er
  wieder da – bewusst so lassen oder streichen.
- „Komplett mit SEO“ ist ein Monatsmodell (449 € × 6). Feyza wollte
  monatliche Posten eigentlich nicht.
- Der Redaktionsbereich steht jetzt bei **Paket 2**, so wie die
  Preistabelle in `Allywerk-Preisliste.pages` es sagt („+ CMS“). Die
  Zeile „In jedem Paket enthalten: Redaktionsbereich“ aus demselben
  Dokument wurde deshalb nicht übernommen – beides zusammen hätte sich
  widersprochen. Falls der Redaktionsbereich doch in beide Pakete soll:
  eine Zeile in `#preise` und in der Preisliste.
- Preise stehen an drei Stellen: hier, in
  `~/Desktop/Allywerk-Preisliste.pages` und im Prüfwerkzeug unter
  Einstellungen. Bei Änderungen alle drei nachziehen.

## Farben

Alle Werte stehen oben in `css/stil.css` als Variablen. Sie sind gegen
WCAG 2.2 AA gemessen: Text mindestens 4,5:1, Rahmen und Bedienelemente
mindestens 3:1. Wer eine Farbe ändert, misst nach.

## Schrift

Atkinson Hyperlegible (Text) und IBM Plex Mono (Zahlen), beide unter
SIL Open Font License 1.1 und **mitgeliefert in `fonts/`**, nicht von
Google geladen. Die Seite stellt damit keine einzige Anfrage an einen
fremden Server – genau das sagt die Datenschutzerklärung zu, also beim
Ändern aufpassen.

Dort liegen nur die Schnitte, die wirklich benutzt werden: Atkinson 400
und 700, Plex Mono 400, 500 und 600, je latin und latin-ext, kein
Kursiv. Zusammen rund 90 KB. Wer eine Schriftstärke ergänzt, lädt die
Datei dazu und trägt sie oben in `css/stil.css` als `@font-face` ein.

## Breite und Geräte

Mit axe geprüft über alle drei Seiten, hell und dunkel, bei 375 und
1280 Pixeln: keine Verstöße. Zusätzlich von Hand bei 320, 390, 640,
768, 1024 und 1280 Pixeln: kein Querscrollen,
keine Bedienfläche unter 24 x 24 Pixeln (WCAG 2.5.8), kein Text, der
aus seinem Kasten läuft. Die Umbruchpunkte stehen in `css/stil.css`:

    38 rem   Ablauf wird zweispaltig
    44 rem   Personen, Leistungen und das dunkle Band werden zweispaltig
    46 rem   Farbbelege werden dreispaltig
    56 rem   Ablauf fünfspaltig, Preispakete nebeneinander
    62 rem   Hero bekommt das Prüffenster daneben

**Der Kopf.** Unter 62 rem fällt der Aufruf rechts weg – er steht im Menü
noch einmal. Unter 30 rem gehen zusätzlich der Scrollstand und der
Trennstrich in der Kapsel, und die Marke wird kleiner. Das Menü wird
unter 52 rem einspaltig. Der Kopf ist dadurch auf jeder Breite rund
70 px hoch; `scroll-padding-top` steht auf 5,5 rem (88 px) und deckt ihn
– sonst landete ein angesprungenes Ziel hinter dem Kopf (WCAG 2.4.11).
Wie das Menü im Einzelnen gebaut ist, steht unter „Kopf, Kapsel und
Menü".

Unter 30 rem schrumpft der Nach-oben-Knopf auf einen runden Pfeil.

**Impressum und Datenschutz stehen in der Fußzeile und unten im Menü.**
Eine Zeit lang standen sie nur in der Fußzeile, weil sie in der alten
Schublade auf dem Handy doppelt erschienen. In der Vollbildfläche sind
sie wieder dabei: Dort ist die Fußzeile gerade nicht sichtbar, und ein
Menü, das den ganzen Bildschirm einnimmt, soll nicht erst geschlossen
werden müssen, um das Impressum zu finden.

**Alle Abschnittsköpfe sind mittig** (`kopfzeile--mitte`), der Text in
den Karten darunter linksbündig. Vorher war die Hälfte der Köpfe links,
die andere mittig – auf dem Handy fiel das sofort auf. Wer einen
Abschnitt ergänzt, nimmt `kopfzeile--mitte`.

**Alle fünfzehn Seiten tragen denselben Kopf.** Er wird aus
`check/index.html` als Vorlage gezogen und von `bauen2.py` überall
ersetzt. Wer die Navigation ändert, ändert `bauskripte/nav.py` oder die
Vorlage – nie eine einzelne Seite.

## Zwei Dinge, die man leicht kaputtmacht

Die Dateien brauchen `<!doctype html>` und `<html lang="de">`. Beides
fehlte bis zum 22.11.2026 – das ist WCAG 3.1.1 auf Stufe A, der
Screenreader liest die Seite sonst auf Englisch vor.

Falls `index.html` je wieder als claude.ai-Artifact veröffentlicht
wird: Dort darf der Doctype **nicht** hinein, den setzt die
Artifact-Hülle selbst. Repo-Fassung und Artifact-Fassung laufen seit
dem 22.11.2026 auseinander; führend ist das Repo.
