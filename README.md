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
    404.html            Fehlerseite, von GitHub Pages ausgeliefert
    css/stil.css        Schriften, Farben, Abstände
    js/navigation.js    Menü, Thema, Scrollstand, saubere Adressen
    js/fragen.js        das Akkordeon bei den Fragen (alle Seiten)
    js/auftritt.js      Texte tauchen auf, wenn sie ins Bild kommen
    js/buehne.js        die Leistungen als Bühne (nur Startseite, ab 64 rem)
    js/weg.js           die Prozessspur als Bühne (Leistungsseiten,
                        ab 56 rem Breite und 38 rem Höhe)
    img/                Logo (hell und dunkel) und Favicon
    fonts/              die beiden Schriften, mitgeliefert
    CNAME               die Domain für GitHub Pages
    worker/kurzcheck.js Prüfdienst für Cloudflare – gehört NICHT auf die Website
    js/fremd/           jsPDF, mitgeliefert statt von einem CDN geladen
    sitemap.xml         12 URLs – ohne die Weiterleitungen, ohne 404,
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

## Was Allywerk ist

**Eine Werbeagentur aus Köln, die barrierefrei arbeitet.** Barrierefreiheit
ist das Markenzeichen, nicht das ganze Geschäft: Sie zieht sich durch
Marke, Website und Inhalte, statt als einzelne Leistung danebenzustehen.

Am 23.12.2026 entschieden. Bis dahin verkaufte die Website eine
Barrierefreiheits-Spezialistin, die auch Websites baut. Geändert wurden
dafür vier Stellen:

| | vorher | jetzt |
|---|---|---|
| Hero | Erreichbar für alle. Und auffindbar. | Werbung, die ankommt. Bei allen. |
| Augenbraue | Zugänglichkeit · Auffindbarkeit · Köln | Werbeagentur · Barrierefreiheit · Köln |
| `<title>` | Websites zugänglich und auffindbar machen | Werbeagentur aus Köln, barrierefrei gedacht |
| Fuß (15×) | Barrierefreies Webdesign, Prüfung nach WCAG 2.2 AA … | Werbeagentur aus Köln. Marke, Website und Inhalte … |

**Branding & Design kommt als Leistung dazu**, Anzeigen nicht. Die
FAQ-Antwort „Was bekommen wir bei euch nicht?" nannte beides; „Branding-
Workshops" ist daraus gestrichen, „Google-Anzeigen" bleibt stehen, weil
es weiter stimmt. Derselbe Absatz sagte „Wir prüfen, bauen und betreuen
**Websites**" – jetzt „Wir **entwerfen**, bauen und betreuen".

**Noch offen nach dem Schwenk:**

- `img/vorschaubild.png` trägt den alten Anspruch eingebrannt
  („Zugänglichkeit und Auffindbarkeit"). Der `alt`-Text ist neu, das
  Bild selbst muss neu gebaut werden.
- Eine Seite `/branding/` gibt es noch nicht – weder im Menü noch als
  Kachel noch in der Sitemap.
- `/ueber/` beschreibt eine Prüferin, keine Agentur.

### Die fünf Schritte auf der Startseite

Seit dem 23.12.2026 beschreiben sie den Weg durch **jeden** Auftrag,
nicht mehr nur den durch eine Prüfung:

| | vorher | jetzt |
|---|---|---|
| 01 | Gespräch | Gespräch |
| 02 | Angebot *(feste Seitenzahl)* | Angebot |
| 03 | **Prüfung** | **Entwurf** |
| 04 | **Bericht** | **Umsetzung** |
| 05 | **Nachprüfung** | **Übergabe** |

Die Startseite verkauft sechs Dinge; drei der fünf Schritte galten nur
für eines davon. Wer eine App bauen lassen wollte, bekam dort „Bericht"
und „Nachprüfung" versprochen.

**Verloren geht nichts.** „Feste Seitenzahl", der PDF-Bericht und die
Nachprüfung stehen weiter auf `/barrierefreiheit/` – diese Seite hat
ihre eigenen fünf Schritte (`PROZESS['pruefen']` in `dienste.py`), und
die sind unverändert.

Der Untertitel nannte „zwei bis drei Wochen" als allgemeine Dauer. Die
Zahl stimmt für eine Prüfung und steht weiter da, jetzt aber mit dem
Zusatz, dass größere Vorhaben gemeinsam geplant werden. Dieselbe
Korrektur in der FAQ-Antwort „Wie lange dauert das?".

Der Zähler links (`js/leiste.js`) zählt weiter mit – nachgemessen 01,
02, 03, 05 beim Durchscrollen; die fünf Schritte stehen unverändert als
`<li class="schritt">` im Markup, nur ihre Texte sind andere.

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

### Alle zehn gleich gebaut

Seit dem 22.12.2026 haben alle Leistungsseiten denselben Aufbau, nach
einem Vorbild, das Feyza mitgebracht hat
(`agentur-pacemaker.de/websites/`):

| | Abschnitt | woher der Inhalt kommt |
|---|---|---|
| 1 | **Kopf** – Brotkrumen, Augenbraue, große `h1`, ein Satz, zwei Knöpfe | `gruppe`, `titel` und der Einzeiler aus `DIENSTE` |
| 2 | **„Was dazugehört"** – die Punkte als Karten | `einleitung` und `punkte` aus `DIENSTE` |
| 3 | **„So gehen wir vor"** – die Schritte als waagerechte Spur | `PROZESS` |
| 4 | **„Häufige Fragen"** – dasselbe Akkordeon wie auf der Startseite | `FRAGEN_SEITE` |

Eine Seite kann dazwischen noch eine **Bildbühne** haben – bisher nur
`/app/`, gespeist aus `BILDBUEHNE`. Siehe „Die Bildbühne auf /app/".

Oder einen Abschnitt über die eigene **Haltung** – bisher nur
`/ki-automatisierung/`, gespeist aus `HALTUNG`. Siehe „Transparenz auf
/ki-automatisierung/".

**`/barrierefreiheit/` hat kein „Was dazugehört"** (Wunsch vom
25.12.2026). Der Abschnitt stand dort als Sechserraster zwischen Kopf
und Kurzcheck; sein Inhalt war die Kurzfassung dessen, was in `BARRIERE`
ausführlich steht – Kurzcheck, Prüfpunkte, Bericht, Umsetzung,
Nachprüfung –, und damit zweimal dasselbe auf einer Seite. Mit ihm ist
`BARRIERE_RASTER` aus `dienste.py` gefallen; wer ihn zurückholen will,
findet beides in der Geschichte.

Übrig bleiben drei Zeichen in `SINNBILD`, die jetzt niemand mehr
benutzt (`blitz`, `liste`, `bericht`). Sie stehen in einer Sammlung,
nicht an einer Stelle – deshalb bleiben sie liegen.

Davor stand auf jeder Seite nur eine Überschrift, ein Absatz daneben
und eine graue Tafel mit einer Liste.

**Umgezogen, nicht neu erfunden.** Der Einzeiler unter der Überschrift
ist derselbe, der im Kachelraster auf der Startseite steht – zweimal
dasselbe Versprechen, nicht zwei verschiedene. Die Karten sind die
`punkte`, die vorher die Liste waren. Neu geschrieben sind nur
**Prozess** und **Fragen**.

**Drei Abläufe für zehn Seiten**, nicht zehn erfundene (`FAMILIE` in
`dienste.py`): `bauen` für Web und App – vier Schritte, `pruefen` für
Barrierefreiheit – die bekannten fünf, `wirken` für SEO, Social Media
und KI – vier Schritte. Was wir bauen, was wir prüfen und was wir in
Gang bringen, läuft jeweils gleich ab; zehn eigene Abläufe wären
zehnmal dieselbe Erzählung mit anderen Wörtern.

**Die Fragen sind Entwürfe.** Dreißig Stück, am 22.12.2026 geschrieben
und von Feyza noch nicht gegengelesen. Keine Preise, keine Zusagen,
keine Rechtsauskunft – die Frage zum BFSG auf `/barrierefreiheit/`
nennt das Datum und verweist für alles Verbindliche an eine
Anwaltskanzlei.

**Die waagerechte Spur** (`.spurweg`) legt die Linie hinter die Ziffern
und lässt sie in der Mitte der ersten und der letzten Spalte beginnen
und enden – `left: calc(50% / var(--halte))`. Liefe sie bis zum Rand,
zeigte sie an, dass es davor und danach weitergeht. Die Zahl der Halte
steht als Klasse am Element (`.spurweg--4`, `.spurweg--5`), weil CSS
die Kinder nicht zählen kann. Unter 56 rem stapelt sich alles
untereinander, mit einer senkrechten Linie zwischen den Ziffern – vier
Schritte nebeneinander auf 375 px wären vier Spalten von 80 px.

Gemessen auf `/app/`, beide Themen:

| | dunkel | hell |
|---|---|---|
| Satz unter der Überschrift | 8,30:1 | 6,31:1 |
| Karte: Titel / Text / Ziffer | 14,20 / 7,46 / 13,78 | 14,56 / 6,56 / 12,85 |
| Halt: Titel / Text / Ziffer | 15,79 / 8,30 | 14,00 / 6,31 |
| Ring um die Ziffer | 3,29:1 | 3,45:1 |

Der Rand der Karten liegt bei 1,28:1. Das ist `var(--rahmen)`, derselbe
Ton wie an allen anderen Karten der Seite: eine schmückende Kante an
einem Textkasten, kein Bedienelement – 1.4.11 verlangt die 3:1 für
Bedienelemente und für Grafiken, die man zum Verstehen braucht.

Ohne JavaScript steht jede Antwort offen da (**0 von 3** zugeklappt,
**0 von 8** Karten und Halten unsichtbar, kein `<button>` im Quelltext).
Auf 390 px stapeln sich die Halte, die Karte ist 358 px breit, die `h1`
40 px groß, kein waagerechter Überlauf.

### Die Prozessspur als klebende Bühne

Ab 64 rem bleibt der Abschnitt „So gehen wir vor" stehen, und die Halte
kommen **nacheinander** – einer je Scrollstück, abhängig von der
Scrollposition. Was einmal da ist, bleibt da. Die Linie wächst mit.
Gesteuert von `js/weg.js`.

**Kein Framer Motion.** Die Seite hat keinen Bauschritt und keine
einzige Abhängigkeit; `useScroll` und `useTransform` machen nichts, was
ein `getBoundingClientRect()` pro Bild und eine Division nicht auch
tun.

**Die volle Spur ist der Ruhezustand, die Bühne der Sonderfall.** Jede
Regel hängt an `.js-weg` auf `<html>`, das nur das Skript setzt – und
nur über 64 rem und nur ohne eingeschaltete Ruhe:

| | Bühne | Halte sichtbar | Linie |
|---|---|---|---|
| ohne JavaScript | nein | 4/4 | voll |
| `prefers-reduced-motion` | nein | 4/4 | voll |
| 390 px | nein | 4/4 | senkrecht |
| 900 px / 1023 px | nein | 4/4 | voll |
| Ruhe eingeschaltet | nein | 5/5 | voll |

Umgekehrt – Bühne als Grundregel – wären ohne Skript vier von fünf
Schritten unsichtbar.

**Der Durchlauf**, gemessen auf `/barrierefreiheit/` (fünf Halte,
Bühne 2271 px, Reise 1514 px):

```
  0 %   1/5   Linie 0,00
 20 %   1/5   Linie 0,20
 40 %   2/5   Linie 0,40
 60 %   3/5   Linie 0,60
 80 %   4/5   Linie 0,80
100 %   5/5   Linie 1,00
```

Halt *k* erscheint bei `(k−1)/n`, der letzte also kurz vor dem Ende –
danach bleibt ein Stück Weg übrig, bevor die Sektion wieder freigegeben
wird. Ohne diesen Rest würde die Spur im selben Augenblick fertig, in
dem die Seite weiterscrollt.

**Abwechselnd über und unter der Linie**, ab 56 rem – nach einem
Referenzbild, das Feyza am 23.12.2026 mitgebracht hat. Jeder Halt ist
dafür ein Raster aus drei Zeilen: oben, die Ziffer, unten. Die Ziffer
sitzt immer in der mittleren, der Text bei ungeraden Halten darunter
und bei geraden darüber, verbunden durch einen kurzen gestrichelten
Faden.

Titel und Text stecken dafür in einer gemeinsamen Hülle
(`.halt__wort`) – sie müssen zusammen die Seite wechseln. Ein `<div>`,
kein `<span>`: Eine `<h3>` ist Flussinhalt und darf in einem `<span>`
gar nicht stehen.

Die Linie liegt jetzt bei 50 % der Höhe statt auf Ziffernhöhe. Alle
Halte sind gleich hoch (die Liste streckt sie), und mit
`1fr auto 1fr` landet die mittlere Zeile bei jedem in der Mitte –
nachgemessen bei vier und fünf Halten: Ziffernmitte und Linie liegen
beide bei y = 132 beziehungsweise 156.

**Die Höhe:** ein Fenster, das stehen bleibt, plus ein halber
Bildschirm je Halt außer dem ersten. Vier Halte sind 2,5 Bildschirme,
fünf sind 3.

**Die Linie** ist ein zweites `::after` über der grauen Spur, gezogen
über `transform: scaleX(var(--fortschritt))` – das läuft auf der
Grafikkarte, nicht über das Layout. `--fortschritt` setzt das Skript
bei jedem Bild; ohne Skript steht dort `1`.

**Ein `::after` wird nach allen Kindern gezeichnet.** Die gewachsene
Linie lief deshalb zuerst mitten durch die Ziffern. Beim grauen
`::before` fiel das nie auf – das wird als *erstes* Kind gezeichnet,
also darunter. Jetzt tragen beide Linien `z-index:0` und die Halte
`z-index:1`. Nachgemessen: Mitte von Kreis 02 ist Untergrund
(23, 18, 31), zwischen 01 und 02 ist Teal (79, 213, 176).

**Notbremse** wie überall: Was nach zwölf Sekunden noch unsichtbar ist,
wird es sofort. Nachgemessen – dreizehn Sekunden auf der Bühne stehen,
ohne zu scrollen: **5 von 5** sichtbar, Linie voll.

### Drei Seiten haben eigene Abschnitte

`/cms/` bringt zwei eigene Abschnitte mit – „Zwei Wege" (WordPress
gegen ein selbst programmiertes System) und „Was Sie in jedem Fall
bekommen". Sie sagen dasselbe wie die Karten, nur ausführlicher, also
fallen die Karten dort weg – und mit ihnen die Überschrift „Was
dazugehört". **Eine Überschrift, unter der nichts steht, ist schlimmer
als keine**: Genau das stand auf `/cms/` eine Viertelstunde lang live,
weil `BAUSTEINE['cms']` nicht ein Rumpf ist, sondern mit `</section>`
beginnt – aus der Zeit, als es *in* einen offenen Abschnitt gesetzt
wurde. Der Schließer wird jetzt abgeschnitten, und eine Zusicherung im
Bauskript fängt es ab, falls jemand den Baustein umschreibt.

### Zwei Seiten haben eigene Abschnitte

`/webdesign/` und `/barrierefreiheit/` tragen zwischen Kopf und Prozess
ihre eigenen Abschnitte statt der Karten – zwei beziehungsweise drei,
jeder eine `h2` mit Sprungmarke (`#dazu`, `#kurzcheck`, `#umsetzung`).
Gebaut wird das aus `WEBDESIGN` und `BARRIERE` in `dienste.py`, nicht
aus `DIENSTE`. Die `h1` steht seit dem 22.12.2026 im Kopf, nicht mehr
im ersten Abschnitt – vorher hätte dort zweimal dasselbe Wort
gestanden.

`/barrierefreiheit/` und `/umsetzung/` waren ein paar Stunden lang
eigene Seiten. Sie sind jetzt **Weiterleitungen** – canonical auf die
Sprungmarke, `noindex, follow`, `meta refresh` mit Zeit 0 und ein
sichtbarer Link darunter. Die Zeit 0 ist nach WCAG 2.2.1 ausdrücklich
erlaubt; verboten wären nur Verzögerungen zwischen 1 und 20 Sekunden.
Löschen wäre einfacher gewesen, hätte aber vorhandene Verweise und
Google-Treffer ins Leere laufen lassen.

**Die Kontakttafel ist weg.** Bis zum 22.12.2026 endete jede
Inhaltsseite mit „Reden wir über Ihre Website“, einer violetten Tafel
zwischen dem letzten Abschnitt und dem Fuß. Der Fuß trägt den Aufruf
jetzt selbst („Kurzcheck starten“), und zwei Aufrufe direkt
untereinander sind einer zu viel.

`bauskripte/bauen2.py` **entfernt** sie seither statt sie anzuhängen
(`ohne_tafel()`): Die zehn Leistungsseiten werden ohnehin neu gebaut,
`index.html`, `/ueber/`, `/kontakt/` und die beiden Rechtsseiten nicht.
Der Ausdruck läuft ins Leere, sobald sie weg ist, und kann deshalb bei
jedem Lauf mitlaufen. `schluss()` und `OHNE_TAFEL` gibt es nicht mehr.

Eine Folge davon: **Die Mailadresse steht nicht mehr auf der
Startseite.** Sie stand in deren eigener Tafel. Zu finden ist sie jetzt
auf `/kontakt/`, im Impressum und in der Datenschutzerklärung.

## Das Kachelraster der Leistungen

Sechs Kacheln, drei Spalten mal zwei Reihen. In der unteren rechten
Ecke jeder Kachel ist ein Kreis **ausgespart**, und darin sitzt der
Pfeil – nach einem Entwurf, den Feyza am 22.12.2026 mitgebracht hat,
und dem Vorbild dribbble.com/shots/23564415.

**Die Ecke unten rechts ist stärker gerundet** als die übrigen drei
(`13px 13px 42px 13px`) – dort sitzt der Pfeil, und die Rundung nimmt
seine Form auf. Feste Pixel und nicht `var(--radius)`: Das Verhältnis
der vier Ecken ist hier der Entwurf, nicht die allgemeine Rundung der
Seite.

**Der Pfeil liegt außerhalb der Fläche und trägt einen Ring** in der
Farbe des Abschnitts (`border: 5px solid var(--lila)`). Dadurch sieht
er aus, als wäre er aus der Kachel ausgespart. `var(--lila)` und nicht
ein fester Wert: Der Abschnitt ist im hellen Thema hell und im dunklen
dunkel, ein fester Ring passte in einem von beiden nicht.

Bis zum 22.12.2026 stand an der Stelle eine `mask-image`, die einen
Kreis aus der Fläche stanzte. Der Ring macht dasselbe mit weniger
Rechnerei – bei der Maske mussten Mitte und Radius auf ein Zehntel
Millimeter zum Knopf passen, sonst blieb ein Splitter stehen. Deshalb
trägt auch nicht die Kachel die Rundung und das `overflow`, sondern die
Fläche darin: Der Pfeil steht außerhalb und darf nicht mitgeschnitten
werden.

`padding-right: 5.4rem` am Textblock hält den Text aus der Ecke heraus.
Nachgemessen bei fünf Breiten: nirgends Text unter dem Pfeil.

**Jede Kachel ist ein `<a>`**, kein Kasten mit einem Link darin – der
Verweis umfasst damit von selbst die ganze Fläche (WCAG 2.5.8). Der
Fokusrahmen liegt um die ganze Kachel, nicht um den Pfeil: Fokussiert
wird der Verweis, und der *ist* die Kachel. Der Pfeil trägt
`aria-hidden`, er sagt dasselbe wie der Titel daneben.

| Breite | Spalten | Kachel |
|---|---|---|
| 1920 / 1440 | 3 | 343 × 377 |
| 1024 | 3 | 304 × 336 |
| 820 | 2 | 368 × 405 |
| 600 | 1 | 552 × 304 |

In einer Spalte fällt das Seitenverhältnis weg: Die Kachel ist dann so
breit wie die Bahn, und 4 : 4,4 davon wäre über 600 px hoch – sechs
davon sind ein langer Weg. Dort steht stattdessen `min-height: 19rem`.

**Die Titel brauchen `hyphens:auto`** samt `overflow-wrap:break-word`:
„Automatisierung" ist länger als die halbe Kachel. Die Seite trägt
`lang="de"`, die Silbentrennung weiß also, wo sie trennen darf.

**Die Texturen** liegen als `<picture>` in der Kachel: Der Browser
wählt WebP oder JPEG selbst (`type` am `<source>`), und alle sechs
Bilder laden `lazy`. Beide Dateien sind fast weiß – gemessen 216 und
239 von 255 im Mittel. Deshalb wird die Struktur vor dem Multiplizieren
gespreizt (`brightness(.61) contrast(5) brightness(.95)`, zusammen eine
Gerade von 0,88–1,0 auf 0,65–0,95); ohne das sähe die Kachel aus wie
ein Verlauf.

**Die beiden Texturen stammen von Freepik.** Feyza hat das am
22.12.2026 gesagt; das erklärt auch das Format, in dem sie ankamen –
ein ZIP mit EPS und JPG und SEO-Ordnernamen, ohne Lizenzdatei. Der
Bildnachweis steht jetzt im Impressum.

**Was dabei noch zu klären ist:** Freepik hat zwei Lizenzen. Mit einem
bezahlten Zugang ist die Namensnennung freiwillig. Beim kostenlosen
Download ist sie **Pflicht**. Viele Hintergründe bei Freepik stammen
vom Hausaccount „freepik"; dann ist „Bild von Freepik" genau die
geforderte Angabe. Stammt die Textur von einer einzelnen Urheberin oder
einem einzelnen Urheber, muss stattdessen deren Name dort stehen.

Der Name lässt sich hier nicht mehr aus den Dateien holen – nachgesehen
am 24.12.2026: `img/textur-a.jpg` und `img/textur-b.jpg` tragen nur
JFIF, DQT, SOF2, DHT und SOS, also keinerlei EXIF, XMP oder IPTC; das
ist die Folge der eigenen Neukodierung. In Git liegen von Anfang an nur
diese kodierten Fassungen (`8efb51b`), und das ZIP von Freepik ist auf
dem Rechner nicht mehr auffindbar.

**Die Titel der beiden Vorlagen sind wiedergefunden** (24.12.2026, aus
den Ordnernamen des entpackten ZIPs im Sitzungsprotokoll vom
18.12.2026):

| Datei | Titel bei Freepik |
|---|---|
| `img/textur-a.jpg` | Soft pastel purple abstract grainy gradient background modern minimal aesthetic texture |
| `img/textur-b.jpg` | White gray abstract gradient background |

Die Dateien im ZIP hießen `1f5398ba-…` und `1dc908eb-…`, also UUIDs und
keine Freepik-Nummern; aus dem Dateinamen führt deshalb kein Weg zur
Seite der Vorlage. Ein automatischer Abruf bei Freepik geht auch nicht,
die Suche antwortet auf Anfragen ohne Browser mit 403.

Bleibt **die Downloadliste im Freepik-Konto.** Sie führt jede
heruntergeladene Datei mit Vorschaubild und Urheber; mit den Titeln oben
ist der Eintrag in einem Schritt zu finden. Wer das nachträgt, ändert
den Absatz „Bildnachweis" in `impressum.html`.

Der Nachweis steht seit dem 24.12.2026 in der von Freepik verlangten
Form „Bild von Freepik" mit Link, statt der vorherigen Umschreibung
„stammen von Freepik". Das ist die richtige und vollständige Angabe,
falls der Hausaccount dahintersteht, und bis zur Klärung in jedem Fall
die bessere.

Unabhängig von der Lizenzstufe gilt bei Freepik: Die Dateien dürfen
nicht als Logo oder Marke eingetragen und nicht als Datei
weitergegeben werden. Als Hintergrund auf der eigenen Seite sind beide
Punkte unproblematisch.

Gemessen mit verstecktem Text, jede Pixelzeile:

| | Ziffer | Titel | Zeile |
|---|---|---|---|
| 01 Webdesign | 18,52:1 | 17,52:1 | 17,83:1 |
| 02 Barrierefreiheit | 11,37:1 | 15,71:1 | 16,53:1 |
| 03 App-Entwicklung | 16,04:1 | 17,38:1 | 17,80:1 |
| 04 KI & Automatisierung | 19,36:1 | 14,74:1 | 14,91:1 |
| 05 Social Media | 14,53:1 | 17,55:1 | 17,58:1 |
| 06 Kurzcheck | 9,42:1 (mint) | 16,41:1 | 16,86:1 |

Das Zeichen im Pfeil: 8,27:1 im dunklen Thema, 5,13:1 im hellen.

**Alle sechs Kacheln haben dieselbe Kontur: eine weiße Haarlinie.**
Zwei hatten bis zum 22.12.2026 mehr – 03 (App-Entwicklung) einen feinen
Mintrand, ein Rest aus einem Auftrag vom 18.12., und 06 (Kurzcheck)
einen mintfarbenen Rahmen als Markierung des kostenlosen Angebots. Beide
standen in der rechten Spalte, und beide sind weg: Feyza wollte sechs
gleiche Rechtecke. Auch der Pfeil auf 06 trägt jetzt dieselbe Farbe wie
die anderen fünf – im hellen Thema war er sonst hellmint statt
dunkelgrün.

**Was den Kurzcheck kenntlich macht, sind Worte und keine Zierde:** Auf
seiner Pille steht „06 · kostenlos", in Mint.

**Nichts folgt hier dem Zeiger.** Am 22.12.2026 standen nacheinander
zwei Fassungen da: erst ein weicher heller Kreis, dann eine echte
Negativmaske (`mix-blend-mode: difference`). Feyza wollte beide nicht.
In der Git-Geschichte liegen sie (`b52220b` und `6866df2`).

Am selben Tag lief die Sektion eine Fassung lang als **waagerechte
Spur** mit Fortschrittsbalken (`ed203e2`, `js/spur.js`). Im Raster sind
alle sechs Kacheln zu sehen – auch der Kurzcheck, der in der Spur
hinter dem Rand lag. Deshalb ist das Raster zurück und der extra Aufruf
zum Kurzcheck im Kopf der Sektion wieder weg.

Davor standen hier acht Zeilen zum Aufklappen, davor ein anderes
Kachelraster. Das Auf- und Zuklappen änderte die Höhe der Seite unter
dem Finger – genau darüber kam die Beschwerde. Seither klappt hier
nichts mehr.

**Das Linienmuster ist weg, und zwar für immer.** Feyza hat es am
17.12.2026 aus dem Kopfbereich genommen, mit der Ansage, es nicht
wieder zu verwenden; `img/linienmuster.svg` und `bauskripte/muster.py`
sind gelöscht. Wer es wiederhaben will, holt es aus der Geschichte –
und fragt vorher nach.

## Die Leistungen als Bühne

Ab 64 rem bleibt der Abschnitt stehen und die sechs Kacheln ziehen
durch: eine füllt das Fenster, die nächste steigt von unten herein, die
vorige geht nach oben weg. Darunter ein Zähler `03 / 06` und eine
Spur, die mitwächst.

**Das Raster ist der Ruhezustand, die Bühne der Sonderfall.** Jede Regel
hängt an `.js-buehne` auf `<html>`, das nur `js/buehne.js` setzt. Ohne
Skript, bei `prefers-reduced-motion`, unter 64 rem und bei
eingeschalteter Ruhe steht das 3×2-Raster – nachgemessen in allen vier
Fällen: **6 von 6** Kacheln sichtbar, Zähler und Spur abgemeldet.

Umgekehrt – Bühne als Grundregel, Raster als Ausnahme – stünde ohne
Skript eine Kachel über der anderen, und fünf von sechs Leistungen
wären unleserlich.

**Unter 64 rem gar nicht erst.** Sechs festgeklebte Bildschirme auf
375 px Breite sind kein Erzählen, sondern ein Hindernis: kein
Überfliegen, kein Zurückspringen, viermal scrollen für das, was vorher
ein Blick war.

**Es zählt die Lage, nicht ein Ereignis** – dieselbe Technik wie bei
`js/auftritt.js`. Ein `IntersectionObserver` meldet nur
Zustandswechsel und kann bei einem Schwung am Rad eine ganze Kachel
überspringen.

**Die Tastatur bestimmt mit.** Fünf der sechs Verweise sind unsichtbar,
bleiben aber im Tabulatorlauf – `pointer-events:none` hält nur die Maus
ab. Wandert der Fokus auf eine verdeckte Kachel, springt die Seite an
deren Stelle, damit Bild und Scrollstand nicht auseinanderlaufen.
Nachgemessen: sechsmal Tab, sechs verschiedene Ziele, jedes Mal wird
die zugehörige Kachel sichtbar und der Zähler zieht mit.

**Die Höhe:** ein Fenster, das stehen bleibt, plus fünf Schritte à
70 dvh – zusammen 4,5 Bildschirme für sechs Kacheln. Die Seite wächst
dadurch von 5293 auf 7622 px. Weniger, und die Kacheln wechseln
schneller, als man lesen kann; mehr, und der Abschnitt wird zur
Sackgasse.

Gemessen bei 1440×900, weißer Text auf der Kachel:

| Kachel | Titel | Zeile |
|---|---|---|
| Webdesign | 17,13:1 | 17,66:1 |
| Barrierefreiheit | 15,39:1 | 16,59:1 |
| App-Entwicklung | 17,11:1 | 17,44:1 |
| KI & Automatisierung | 14,77:1 | 15,52:1 |
| Social Media | 17,09:1 | 17,59:1 |
| Kurzcheck | 15,41:1 | 16,59:1 |

Der Leseschleier wird auf der Bühne mitgestreckt – die Kachel ist 530
statt 377 px hoch –, und das macht den Kontrast besser, nicht
schlechter.

Zähler **7,24:1** (dunkel) und **5,79:1** (hell), Ziffer 13,78:1 und
12,85:1. Die Spur trägt `aria-hidden` und sagt dasselbe wie der Zähler
in Worten, ist also schmückend; sie liegt trotzdem über 3:1
(ungefüllt 3,08:1 dunkel, 4,33:1 hell).

**Nicht in `ch` messen, was eine andere Schriftgröße trägt.** Eine
`max-width:34ch` auf `.kachel__wort` waren rund 290 px, weil `ch` an
der Schriftgröße des Elements selbst misst und `.kachel__wort` die
kleine trägt – „App-Entwicklung" brach nach der ersten Silbe. Die
Schranke gehört an die Zeile, wo sie gemeint ist.

## Die Bildbühne auf /app/

Links drei Sätze, die beim Scrollen nacheinander kommen, rechts ein
Handy mit einer App darauf (Wunsch vom 24.12.2026, nach einer Vorlage,
die Feyza mitgebracht hat: Text links, Oberfläche rechts, am Rand
auslaufend).

**Die Mechanik ist geliehen, nicht neu gebaut.** Es ist dieselbe
klebende Bühne wie die Gabel auf `/webdesign/`: `.wegbuehne` außen,
`js/weg.js` rechnet bei jedem Bild nach, wie weit sie durchlaufen ist,
und setzt `halt--da`. Neu ist nur, dass `weg.js` jetzt auch `.appspur`
als Spur erkennt und dass es eine Höhe `--3` gibt. Eine Linie hat diese
Spur nicht; `--fortschritt` läuft dort ins Leere, und das ist billiger
als ein Sonderfall im Skript.

**Die beiden Geräte sind wieder das Foto.** Zwischendurch waren sie
Markup – und das ist eine Geschichte, die hier stehenbleiben soll,
damit sie niemand ein zweites Mal durchläuft.

Zwei Wünsche kamen am 24.12.2026 nacheinander: *„Quali verbessern"* und,
mit einem Dribbble-Video dazu, *„so könnte es animiert sein"*. Mit einem
Foto ist beides einzeln schon nicht zu haben: Ein Foto hat so viele
Bildpunkte, wie es hat – gemessen 337 je Gerät –, und bewegen kann sich
darin nichts. Also wurden Gerät, Bildschirm, Zeichen und Stadtplan aus
Text und Formen nachgebaut (`bauskripte/appschirm.py`, in der
Geschichte). Das funktionierte: scharf in jeder Größe, die CO₂-Zahl
zählte hoch, die Zeilen bauten sich gestaffelt auf.

**Feyza wollte trotzdem das Foto** („bild nutzen bitte"). Nachgebaute
Oberflächen sehen nachgebaut aus; das Foto sieht aus wie eine App. Das
ist ihre Entscheidung, und sie ist nachvollziehbar.

Geblieben ist aus dem Umweg das Wissen, was ein Foto kostet – und zwei
Lehren, die nichts mit dem Bild zu tun haben: Eine Klasse darf hier
nicht `halt` heißen (die gehört der Prozessspur und wird unter `js-weg`
global unsichtbar; im Gerät wäre sie hängengeblieben), und ein Bauteil,
das eine App zeigt, darf nicht `var(--karte)` und `var(--ink)` benutzen
– im dunklen Thema stand sonst ein violetter Bildschirm da.

**Die Geräte kommen nacheinander.** Mit dem ersten Satz die Eingabe, mit
dem zweiten das Ergebnis – gebunden an dieselben Schritte wie der Text,
über `:has()` auf `.halt--da`. Dafür liegen sie als zwei Dateien vor,
nicht als eine; nebenbei lädt ein Besucher auf dem Telefon nur, was er
sieht. Was im Video *innerhalb* des Bildschirms passiert, bleibt damit
außen vor.

Die Geräte wandern nicht quer über die Seite: Ein wanderndes Bild war
beim Dashboard auf `/webdesign/` ausdrücklich nicht gewollt.

**Die Bühne fängt bei null an** (`wegbuehne--ab-null`, wieder gesetzt
am 24.12.2026). Ohne das zeigt `js/weg.js` den ersten Halt schon im
ersten Bild – das erste Gerät *stand* dann einfach da, statt zu
erscheinen. Genau dieselbe Meldung kam vorher zum WordPress-Kasten auf
`/webdesign/`, und es ist derselbe Schalter.

**Auch die Überschrift kommt erst auf der Bühne** (24.12.2026).
Vorher blendete `js/auftritt.js` sie schon beim Hereinscrollen ein, und
wenn die Bühne anfing, *stand* sie da, statt zu erscheinen – dieselbe
Meldung wie beim ersten Gerät, nur eine Stufe früher.

Sie hängt nicht an einem Halt, sondern unmittelbar am Fortschritt: Die
ersten zwölf Prozent der Bühne blenden sie ein, noch vor dem ersten
Satz. Ein eigener Halt wäre falsch – dann stünde am Anfang ein völlig
leerer Bildschirm. `--fortschritt` setzt `js/weg.js` auf `.appspur`,
und die `kopfzeile` liegt darin.

Gemessen bei 1000 × 625:

| Bühne durchlaufen | Überschrift | Sätze | Gerät 1 | Gerät 2 |
|---|---|---|---|---|
| 4 % | **0,30** | – | – | – |
| 23 % | 1 | – | – | – |
| 42 % | 1 | 1 | **erscheint** | – |
| 61 % | 1 | 2 | da | **erscheint** |
| 81 % | 1 | 3 | da | da |

Ohne Skript steht `--fortschritt` auf 1, die Überschrift ist also
einfach da – nachgemessen `opacity:1`, `translate:none`.

**Größer, seit dem 24.12.2026** („bisschen groß"). Was das kostet, ist
gemessen, nicht geschätzt:

| Fenster | je Gerät | Dichte | Lücke zum Text |
|---|---|---|---|
| 896 × 608 | 202 px | 1,67× | 58 px |
| 1000 × 625 | 226 px | 1,49× | 67 px |
| 1200 × 800 | 267 px | 1,26× | 90 px |
| 1440 × 900 | 267 px | 1,26× | 205 px |

Unter dem Einfachen wäre es Hochrechnen – dort liegt die Grenze, nicht
beim Geschmack.

**Die Textspalte musste dafür zurück**, von 56 auf 44 Prozent: Die
größeren Geräte reichen weiter nach links, und der Text lief darunter.
Gemessen bei 1000 × 625 endete er auf 556 px, das erste Gerät begann auf
511. Jetzt endet er auf 444.

**Wo die Geräte hängen.** Nicht in der Textspalte, sondern absolut am
rechten Rand der Bühne, mittig in der Höhe, mit etwas Abstand zur
Fensterkante.

**Ohne Verlauf und ohne Anschnitt.** Die erste Fassung war näher an
Feyzas Vorlage: Das Bild lief rechts 2,5 rem über den Rand hinaus und
unten über eine Maske aus (`mask-image`, 58 % bis 96 %). Sie wollte am
24.12.2026 beides nicht – jetzt stehen die Geräte ganz da.

Eine Lehre bleibt: Abgeschnitten werden musste damals `.appschau`, nicht
das Fenster des Browsers. `overflow` auf einem *Vorfahren* der klebenden
Bühne würde das Kleben abschalten, und ohne Schnitt gäbe es einen Balken
zum Querscrollen. `.appschau` liegt **in** dem klebenden Fenster, nicht
darum – deshalb ging es dort.

**Das Maß gibt die Höhe vor, nicht die Breite** – sonst wären die
Geräte auf einem flachen Fenster höher als die Bühne.

**Zwei Größen je Gerät** (25.12.2026). Die Datei hat 337 Punkte je
Gerät, dargestellt werden 191 px bei 390, 226 px bei 1000 und 267 px ab
1200 – auf einem Zweifach-Schirm also bis zu **534 echte Punkte**. Mit
nur einer Datei rechnet der Browser dort hoch, und zwar glatt; genau
das war die Unschärfe.

Die `-2x`-Fassung nimmt ihm das ab: Lanczos auf die doppelte Größe,
dazu ein Hauch Nachschärfen (Radius 1,0, 60 %, Schwelle 2 – darüber
bekamen die Knopfkanten einen hellen Saum). Geschärft wird nur die
Farbe, nicht das Alpha; ein geschärftes Alpha gibt eine ausgefranste
Silhouette.

**Das erfindet keine Einzelheiten.** Es geht allein darum, *wer*
hochrechnet. Gemessen an der Kantenschärfe des fertig gerenderten
Bildes bei 1440 × 900 und doppelter Punktdichte:

| | Datei | Kantenschärfe |
|---|---|---|
| vorher | `app-fahrt-2.webp` (337 px) | 2,268 |
| jetzt | `app-fahrt-2-2x.webp` (674 px) | **2,552** |

Das sind 12,5 % mehr. Geprüft, welche Datei der Browser wirklich holt:
bei einfacher Punktdichte die kleine (226 von 337 Punkten reichen), ab
doppelter die große. Ein Zweifach-Schirm lädt damit 119 KB statt 70 –
die große Fassung liegt nur als WebP vor, als PNG wäre sie die
Rückfallebene einer Rückfallebene.

Wer wirklich mehr Einzelheiten will, braucht eine höher aufgelöste
Vorlage; aus 337 Punkten holt keine Rechnung welche heraus.

**Die Höhenschranke von `weg.js` ist von 40 rem auf 38 rem gefallen.**
640 px lagen knapp **über** Feyzas Fenster von rund 625 px – auf ihrem
Schirm lief deshalb keine einzige Bühne, auf keiner Seite. Die neue
Zahl ist gemessen: Der Inhalt jeder Bühne auf jeder Seite wurde bei
608 px Fensterhöhe in drei Breiten nachgerechnet (896, 1000, 1280 px).

| Bühne | 896 × 608 | 1000 × 608 |
|---|---|---|
| `/app/` Bildbühne | 608 von 608 | 608 von 608 |
| `/app/` Prozessspur | 527 | 489 |
| `/webdesign/` Gabel | 366 | 369 |
| `/barrierefreiheit/` Bogen | **591** | 549 |

Tiefer geht es nicht ohne Verlust: Bei 544 px ragt derselbe Bogen 47 px
hinaus.

Damit der Text der Bildbühne in ein Fenster passt, hängen seine Größen
an `dvh`, nicht nur an `vw`. Vorher stand die Textspalte bei 1000 × 625
genau 639 px hoch – 14 px mehr, als da waren. Jetzt sind es 419 px.

**Das Raster von `.halt` muss zurückgesetzt werden.** Es bringt die
Prozessspur mit – Ziffer in einer 3,1-rem-Spalte, Wort daneben – und ab
56 rem obendrein `justify-items:center`. Hier steht nur eine Überschrift
mit einem Absatz. Zurückgesetzt wird deshalb das **ganze** Raster, nicht
einzelne Eigenschaften, genau wie bei `.gabel .halt`; zwei Klassen
schlagen die eine der späteren Regel, die Reihenfolge im Stylesheet
spielt also keine Rolle. Beim ersten Versuch stand die Überschrift
dadurch zusammengequetscht in der schmalen Ziffernspalte.

**Das Bild.** `bauskripte/appbild.py` macht aus Feyzas Aufnahme
(`app-fahrt-roh.png`) die vier Dateien in `img/`. Viel ist nicht zu tun
– der Grund ist schon freigestellt. Drei Dinge doch:

- **Zuschneiden.** Die Rohdatei ist 1344 × 756, die Geräte darin nur
  783 × 687. Der Zuschnitt braucht eine Schwelle von 8: Über die ganze
  Datei liegen einzelne Punkte mit Alpha 1 bis 8 verstreut, mit
  Schwelle 0 umfasst der Kasten deshalb das ganze Bild.
- **Trennen.** Gesucht werden senkrechte Spalten ohne einen einzigen
  sichtbaren Punkt; dazwischen liegen die Geräte (0–337 und 446–783).
- **Die Farbe nach außen fortschreiben.** Wo Alpha 0 ist, steht in der
  Rohdatei noch Grau. Sichtbar ist das nie, aber Skalieren und WebP
  rechnen damit weiter und ziehen es als grauen Saum in die Kante.

Die Kodierung ist gemessen, und zwar nur über die *sichtbaren* Punkte –
über das ganze Bild kommt Unsinn heraus, weil die Kodierer die Farbe
unsichtbarer Punkte beliebig verwerfen. WebP q92 ist der Knick: 69 KB
bei 37,1 dB, während q96 für 0,3 dB 19 KB mehr kostet. Das PNG ist auf
256 Farben gezählt und damit die kleinere der beiden Dateien; es ist
ohnehin nur die Rückfallebene.

**Die App gibt es nicht.** Sie ist eine Darstellung, kein
Kundenprojekt; die Strecke und alle Zahlen sind erfunden – die
CO₂-Werte ausdrücklich eingeschlossen. Das steht im Alternativtext
beider Bilder und im Bildnachweis im Impressum. Sichtbar auf der Seite
steht es nicht – eine Bildunterschrift „Beispiel" war am 24.12.2026
ausdrücklich nicht gewollt.

Beide Bilder tragen den Hinweis, nicht nur eines: Wer nur eines davon
vorgelesen bekommt, soll es trotzdem erfahren.

**Die Texte sind ein Entwurf und von Feyza nicht geprüft.**

## Der Kopfbereich auf /ueber/

Seit dem 25.12.2026 hat `/ueber/` einen eigenen Kopfbereich: dunkel
oben, ein Lichtbogen von unten, darin das Zeichen, die `h1`
„Über uns"
und ein Satz. Nach einer Vorlage, die Feyza mitgebracht hat.

**Dieselbe Hülle wie die Startseite**, `.hero` und `.hero__tafel`, nur
mit `hero--knapp`. Das ist nicht nur Formsache: An `.hero` hängen die
Regeln, die den Seitenkopf hell beschriften, und `js/navigation.js`
sucht `.hero__tafel`, um ihn wieder umzuschalten, sobald man vorbei
ist. Ohne beides stünde die dunkle Marke auf dunklem Grund.
Nachgemessen: Bei `scrollY 0` ist das Logo weiß, ab 360 px trägt der
Kopf `kopf--fest` und das Logo wieder `--ink`.

Knapper als auf der Startseite: Dort füllt der Kopfbereich das Fenster
(100 dvh), hier sind es `clamp(22rem, 58dvh, 30rem)` – gemessen 412 px
bei 1000 × 625. Er soll ein Auftakt sein und kein Vorhang.

**Der Lichtbogen steigt höher und heller.** Auf der Startseite steht
Text bis weit nach unten, und jede Stelle muss 4,5:1 schaffen; hier
endet der Text in der oberen Hälfte. Der eigentliche Bremser war aber
nicht der Bogen, sondern der **Leseschleier**: Er dunkelt unten noch
einmal ab, damit dort Text trägt. Gemessen, Mitte oben gegen Mitte
unten:

| | oben | unten |
|---|---|---|
| mit dem Schleier der Startseite | 52 | 43 |
| ohne Leseschleier | 59 | 99 |
| ohne Abdunklung | 52 | 55 |
| **jetzt** (Schleier läuft nach unten aus) | 48 | **90** |

Gegengeprüft am fertigen Bild, mit ausgeblendetem Text, gegen den
**hellsten** Punkt hinter der Schrift: Überschrift 14,82:1,
Unterzeile 5,82:1.

**Über der Überschrift stand zuerst ein Ring**, ein gerechneter
Kegelverlauf mit ausgeschnittener Mitte. Hübsch, aber beliebig: Ein
Ring sagt nichts über diese Seite. Seit dem 25.12.2026 steht dort das
Zeichen selbst, `img/zeichen.svg`, derselbe Pfad wie im Fuß – als
Maske geladen, nicht als `<img>`: Die Datei liegt dann im Stylesheet,
wird auf keiner Seite vorgelesen, und die Farbe kommt aus `background`.
Das Seitenverhältnis ist das des Zeichens (332 zu 172), nicht 1:1 –
sonst ließe `contain` oben und unten Luft.

**Feste Farben, keine Variablen.** Der Ring nahm `var(--violett-hell)`
und `var(--teal)`, und beide kippen mit dem Thema: hell `#7e5ba6` und
`#0e7c66`, dunkel `#5f4583` und `#4fd5b0`. Die Tafel kippt nicht, sie
ist immer dunkel – der Ring sah also in den beiden Themen verschieden
aus, ohne Grund. Nachgemessen im Mittel 6,0:1 gegen den Grund im
hellen Thema, 7,3:1 im dunklen. Dieselbe Falle wie bei den
App-Bildschirmen, die dem Thema folgten.

Mit festen Farben ist es in beiden Themen dasselbe Bild. Gemessen
wurde über eine Deckungsmaske – das Zeichen einmal deckend weiß,
einmal deckend schwarz aufgenommen, der Abstand dazwischen ist die
Deckung je Pixel – und nur über die voll gedeckten Pixel gerechnet;
Kantenpixel sind Mischwerte und sagen nichts über die Farbe. 11 794
solche Pixel, der schlechteste davon **12,0:1**, in beiden Themen
gleich.

Es trägt `aria-hidden`; was die Seite sagt, steht daneben.

Die bisherige `h1` ist zur `h2` geworden (eine Seite hat eine `h1`),
und ihre Augenbraue heißt jetzt „Wer dahintersteht" statt „Über uns" –
sonst stünde dasselbe Wort zweimal untereinander.

## Der Steckbrief auf /ueber/

Bis zum 26.12.2026 stand unter „Wer dahintersteht" eine einzelne
`.person`-Karte: ein Rechteck mit Rahmen, Schatten und eigener Fläche.
Eine Karte allein in einem einspaltigen Raster sieht aber nicht nach
Entwurf aus, sondern nach übrig gebliebenem Kasten – rechts daneben
blieb die halbe Bahn leer. Feyza wollte das Rechteck weg.

Jetzt **zwei Spalten ohne Kasten**: links wer, rechts was. Erst ab
`52rem` nebeneinander; darunter stehen sie untereinander und lesen sich
als Absatz mit Liste.

**Die linke Spalte ist 16rem breit, nicht 14.** Die Rolle steht in
Versalien mit `0.12em` Sperrung – „GESTALTUNG, TECHNIK & PRÜFUNG"
braucht so rund 15rem. Bei 14rem brach sie um, und der Satz darunter
lief auf vier sehr schmale Zeilen. Nachgemessen bei 1000 × 625: Rolle
eine Zeile, Satz drei.

**Die Zeilen trennt je eine Haarlinie an der Zeile** (`border-top`),
kein Raster aus `gap:1px` mit Hintergrund. Der Abschnitt hat hier keine
eigene Fläche; ein Gitter aus Zwischenräumen bräuchte eine, und ohne sie
wäre jede Lücke ein grauer Block statt einer Linie. Die letzte Zeile
bekommt unten ihre eigene Linie, sonst hörte die Liste mitten im Nichts
auf, während sie oben sauber anfängt.

Ab `38rem` steht das Wort links und die Erklärung rechts. Darunter wäre
die linke Spalte so schmal, dass „KI & Automatisierung" selbst umbräche
– dann stehen beide lieber untereinander.

**Die Regeln für `.person` sind gelöscht, nicht ungenutzt
stehengeblieben.** Die Klasse kam auf keiner anderen Seite vor; sie ist
auch aus der Liste der Karten gefallen, die beim Scrollen auftauchen
(`.leistung,.paket,.halbe,.schritt`). `.halbe` bleibt – die
Leistungsseiten bauen damit ihre Prozess-Halte.

**Die fünf Punkte folgen den fünf Leistungsseiten** und sind aus deren
eigenen Beschreibungen gezogen, damit auf `/ueber/` nichts versprochen
wird, was dort nicht steht.

Gemessen bei 1000 × 625 und 390 × 844, beide Themen: Wort 14,00:1 hell
und 15,79:1 dunkel, Erklärung 6,31:1 und 8,30:1, die Rolle 4,93:1 und
10,04:1, der Satz 6,31:1 und 8,30:1. Die Haarlinie liegt bei 1,26:1 und
1,42:1 – derselbe `--rahmen`, der überall sonst die Karten umrandet.
Kein Querbalken. Die Überschriftenfolge ist dabei gerade geworden:
„Feyza Keles" war eine `h2` neben der Abschnitts-`h2` und ist jetzt eine
`h3` darunter.

## Der Schleier auf der violetten Bahn

Beim Abnehmen der Rahmen auf `/ueber/` ist ein älterer Fehler
aufgefallen. `--auf-violett-soft` (#e6daf5) trägt auf jeder `.band`
den Fließtext. Am Farbwert steht seit jeher „6,1:1 auf der
Verlaufsmitte" – und genau das war die Lücke: Gemessen wurde die
**Mitte**. Der Verlauf wird zu einer Seite hin heller, und dort fiel
derselbe Ton unter die Grenze von 1.4.3.

Gemessen über jede Textstelle aller drei Bahnen (`/ueber/`, `/app/`,
`/webdesign/`), bei 1000, 390 und 1440 Bildpunkten Breite, jeweils
gegen den hellsten Punkt, der wirklich dahinterliegt:

| | vorher | jetzt |
|---|---|---|
| `/ueber/` | 4,08:1 | **4,76:1** |
| `/webdesign/` | 4,08:1 | **4,70:1** |
| `/app/` | 4,48:1 | **4,90:1** |

**Zwei naheliegende Wege waren verbaut.** Den hellen Fleck in
`.band::before` zu dimmen bringt nichts – nachgemessen bei `.13`,
`.10`, `.08` und `.06` immer rund 4,0:1, weil die hellste Stelle
hinter dem Text gar nicht unter dem Fleck liegt. Und
`--auf-violett-soft` aufzuhellen ginge kaum: Gegen diesen Grund
schafft selbst reines Weiß nur 5,37:1, der weiche Ton müsste also auf
83 Prozent der Weiß-Helligkeit – dann wäre er von den Überschriften
nicht mehr zu unterscheiden, und die Abstufung auf der Bahn wäre weg.

Stattdessen liegt jetzt ein dünner dunkler Schleier im
Hintergrundstapel von `.band`, zwischen Körnung und Verlauf:
`linear-gradient(rgba(14,8,24,.11), …)`. **Dort und nicht an
`--verlauf`** – an dem hängen auch die Knöpfe und das Kürzel-Rund auf
`/ueber/`, die sollen sich nicht mitverdunkeln. Unter der Körnung,
damit die weiter auf dem fertigen Ton sitzt.

Die Stärke ist gemessen, nicht geschätzt: `.05` ergibt 4,32:1, `.07`
ergibt 4,45:1, `.09` ergibt 4,53:1, `.11` ergibt 4,69:1. Genommen ist
`.11`; `.09` läge nur drei Hundertstel über der Grenze.

### Zwei Fallen in dieser Messung

**Der Seitenkopf und der Nach-oben-Knopf schweben über der Bahn.**
Bleiben sie stehen, fängt die Messung ihr Weiß ein und meldet 1,34:1,
wo der Text in Wahrheit gar nicht unter ihnen liegt. Und
`visibility:hidden` am Vater reicht nicht: `.nach-oben--da` setzt
`visibility:visible` und holt den Knopf zurück. Es braucht
`display:none` – alle drei liegen `fixed` oder absolut, der Umbruch
ändert sich also nicht.

**Die Emulation des hellen Themas ist Pflicht.** Ein Durchlauf ohne
`prefers-color-scheme: light` misst im dunklen Thema; die Bahn ist
dort dunkler, und dieselbe Stelle meldete 6,36:1 statt 4,08:1.

## Die Brotkrume

`<nav class="brotkrumen" aria-label="Brotkrumen">` mit drei Stufen:
**Start / Leistungen / Seitenname**, die letzte mit `aria-current="page"`
(25.12.2026, gewünscht für `/webdesign/`).

Sie steht auf **allen** Leistungsseiten so, nicht nur auf der einen.
Zwei verschiedene Brotkrumen auf Schwesterseiten wären für Besucher
verwirrend und für den Generator eine Sonderregel ohne Grund.

Dabei ist ein Fehler mit herausgefallen: Die letzte Krume nannte
vorher die **Gruppe** statt der Seite. Auf `/app/` stand „Leistungen /
Web & App" – eine Brotkrume, die nicht sagt, wo man steht. Jetzt nennt
sie den Seitentitel, auf jeder Seite.

**Nur die Schrägstriche sind blass.** Vorher griff `.brotkrumen span`
auf alle Spans; seit die letzte Krume selbst einer ist, trifft die
Regel nur noch die mit `aria-hidden`. Die aktuelle Seite steht in
`--ink` statt `--ink-soft`: 14,00:1 im hellen und 15,79:1 im dunklen
Thema, die Verweise daneben 6,31:1 und 8,30:1.

Die Verweise sind 29 px hoch – WCAG 2.5.8 verlangt 24.

**Die Augenbraue** trägt normalerweise die Gruppe aus `DIENSTE`
(„Web & App", „Marketing", „KI"). Wo in `KOPFTEXT` ein Eintrag steht,
gilt statt dessen die Nummer der Kachel auf der Startseite:
`/webdesign/` 01, `/barrierefreiheit/` 02, `/app/` 03,
`/ki-automatisierung/` 04, `/social-media/` 05. Damit sind alle
Leistungsseiten versorgt, die auf der Startseite eine Kachel haben; die
vier übrigen – `ux-ui`, `hosting`, `seo` und `texte-und-bilder` – haben
keine und tragen weiter ihre Gruppe.

## Der Transparenz-Abschnitt

Ein eigener Abschnitt zwischen „Was dazugehört" und dem Prozess
(25.12.2026). Er sagt, was die Seite sonst nur verspricht: dass wir KI
selbst benutzen, und wofür nicht. Eine Agentur, die Automatisierung
verkauft und verschweigt, womit sie arbeitet, verkauft eine Haltung,
die sie selbst nicht hat.

Er steht auf zwei Seiten, aus `HALTUNG` in `dienste.py`:

- **`/ki-automatisierung/`** – „Wir nutzen KI auch selbst – offen und
  begrenzt." Dort stehen die Werkzeuge mit Namen.
- **`/social-media/`** – „Wir nutzen KI auch für Vorarbeit – die
  Freigabe bleibt Handarbeit." Dort stehen Gewerke statt Namen:
  Redaktion, Untertitel, Grafik, KI über die Schnittstelle. Das ist
  kein Versehen – welches Schnittprogramm jemand benutzt, interessiert
  niemanden; dass Untertitel nicht geraten werden, schon.

**Die Werkzeuge stehen mit Namen da** – ChatGPT, Claude, Gemini,
Perplexity, Midjourney, Adobe Firefly, ElevenLabs und Make. Das ist
eine Festlegung: Wechselt eines, muss `HALTUNG` in `dienste.py`
mitwandern. IONOS stand bis zum 25.12.2026 dabei und ist auf Feyzas
Wunsch heraus – es ist Hosting, keine KI.

**Acht und nicht sieben**, damit in jeder Anordnung jede Zeile voll
bleibt: Acht geht glatt durch vier, zwei und eins auf.

**Ohne Verweise.** Es sind fremde Dienste; ein Verweis darauf wäre
Werbung für sie statt Auskunft für den Leser. Deshalb auch keine
Hover-Bewegung an den Kästen – es gibt nichts anzuklicken. Und deshalb
ist der Rand bei 1,28:1 kein Verstoß gegen WCAG 1.4.11: Der gilt für
Bedienelemente, und das sind diese Kästen nicht.

**Ohne Tünchung, und zwar fest statt gerechnet.** Der Abschnitt steht
unmittelbar hinter „Was dazugehört", und das ist getüncht; zwei
getünchte Bänder nebeneinander sehen aus wie ein einziges, doppelt
hohes. Dass danach der Prozess ebenfalls hell ist, fällt kaum auf – er
bringt seine eigene Spur mit, und dieselbe Reihenfolge steht auf
`/webdesign/` schon so.

**Zwei Aufbauten, je Seite einer.** Welcher gilt, steht als sechstes
Feld in `HALTUNG`:

| | `/ki-automatisierung/` | `/social-media/` |
|---|---|---|
| Aufbau | `mitte` | `paar` |
| Überschrift | mittig | rechts, linksbündig |
| Raster | volle Breite darunter | links daneben |
| Spalten bei 1100 px | 4 | 2 |

Der mittige Aufbau war zuerst da und stand kurz auf beiden Seiten.
Feyza wollte das Paar auf `/social-media/` – und auf der KI-Seite
sollte es bleiben, wie es war. Mit acht Werkzeugen passt der mittige
Aufbau dort auch besser: vier nebeneinander, darunter noch einmal vier.

Im Paar steht das Wort **im Markup zuerst**, damit es auf dem Handy
oben liegt und zuerst vorgelesen wird; getauscht werden nur die
Spalten – dieselbe Lösung wie beim Kurzcheck (`.paar`). Zu tabben gibt
es in diesem Abschnitt nichts, die Reihenfolge im Markup ist also auch
die, die zählt. Zwei Spalten statt vier, weil dort nur die halbe Seite
zur Verfügung steht.

**Keine Kästen.** Die erste Fassung stellte die Werkzeuge in gefüllte
Karten mit Rahmen; Feyza wollte „ohne Rechteck dahinter". Geblieben
sind die Haarlinien zwischen den Spalten – sie trennen, ohne eine
Fläche aufzuspannen.

Die Linien sitzen deshalb **an den Feldern** (`border-left`), nicht am
Raster: Die sonst übliche Technik – `gap:1px` und ein Grund im
Behälter, wie bei `.raster` – braucht genau die Fläche, die hier weg
soll. Welches Feld eine Linie bekommt, hängt an der Spaltenzahl, und
die wechselt mit der Breite; in der ersten Spalte wäre sie ein Strich
im Nichts. Einspaltig trennen waagerechte Linien.

Kein Hintergrund, kein Rahmen um das Raster – beides gemessen auf
`rgba(0, 0, 0, 0)` beziehungsweise `0px`. Kontraste: Name 14,56:1
(hell) und 14,20:1 (dunkel), Text 6,56:1 und 7,46:1.

Beide Aufbauten bei 1100, 700 und 390 px nachgemessen: Spalten 4/2/1
beziehungsweise 2/2/1, kein Querbalken, und bei 390 px stehen Wort und
Raster überall untereinander.

**Zwei Absätze in einer Kopfzeile gibt es hier zum ersten Mal.** Ohne
`.kopfzeile p + p` stießen sie ohne Luft aneinander und lasen sich wie
einer. Die Regel greift sonst nirgends – nachgezählt über alle Seiten.

Ein dritter Absatz stand am 25.12.2026 kurz darunter: dass nicht alles
im Raster täglich mitläuft. Feyza wollte ihn wieder weg. Damit steht
die Liste wieder im reinen Präsens – wer sie ändert, sollte wissen,
dass Perplexity, Midjourney, Adobe Firefly und ElevenLabs an dem Tag
noch nicht im täglichen Einsatz waren.

**Drei Dinge weichen auf diesen Seiten vom Rest ab**, jedes über eine
eigene Tabelle, damit keine andere Seite mitwandert:

- `KOPFTEXT` trennt Brotkrume und Augenbraue. Sonst tragen beide die
  Gruppe aus `DIENSTE`; hier nennt die Brotkrume die Seite selbst und
  die Augenbraue die Nummer der Kachel auf der Startseite. Das lässt
  sich **nicht** verallgemeinern: Vier der sieben Leistungsseiten –
  `ux-ui`, `hosting`, `seo` und `texte-und-bilder` – stehen auf der
  Startseite gar nicht als eigene Kachel und haben deshalb keine
  Nummer. Eingetragen sind `ki-automatisierung` (04) und
  `social-media` (05).
- `PROZESS_SEITE` schlägt die Familie. Sonst teilen sich die Seiten
  drei Abläufe (siehe `FAMILIE`); zehn erfundene wären zehnmal
  dieselbe Erzählung. Hier ist er wirklich ein anderer: Es geht nicht
  um Entwurf und Umsetzung, sondern darum, welche Felder überhaupt
  durchgelassen werden und wo ein Mensch zustimmen muss.
- `HALTUNG` baut diesen Abschnitt.

Geprüft, dass die Geschwisterseiten unberührt bleiben: Beim Neubau
ändert sich nur `ki-automatisierung/index.html`.

## Die Fragen

Acht Fragen am Ende der Startseite, mittige Überschrift und darunter
eine Spalte – **genau derselbe Abschnitt wie auf allen anderen Seiten**
(Wunsch vom 24.12.2026). Vorher stand er hier neben derselben klebenden
Leiste wie der Ablauf darüber, mit einem Knopf „Frage stellen" links;
der Knopf ist damit weg, weil ihn die anderen Seiten auch nicht haben.
Zum Schreiben ruft weiterhin der Satz unter der Überschrift auf, und der
Schlussabschnitt darunter tut es mit Knopf.

Nachgemessen bei 1000 px Fensterbreite, Startseite gegen drei
Leistungsseiten: Fragenspalte **793 px breit, 103 px von links**,
Überschrift auf 500 px zentriert – auf allen vier identisch.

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

**Es ist immer nur eine Frage offen** (Wunsch vom 24.12.2026). Vorher
klappte jede für sich, und das hatte einen Grund: Schließt sich beim
Öffnen die vorige, wandert der Boden unter dem Finger – genau darüber
kam damals eine Beschwerde.

**Der erste Versuch, das aufzufangen, war falsch.** Er hielt die
angeklickte Überschrift fest, indem er die Seite um dieselbe Strecke
mitscrollte: Die vorige fiel ohne Animation zu (`frage--sofort`,
`transition:none`), das Skript maß die Differenz und glich sie mit
`scrollBy` aus – `behavior:'instant'`, weil `html`
`scroll-behavior:smooth` trägt. Gemessen stand die Überschrift danach auf
**0,1 px** genau still, wo sie ohne Ausgleich um 202 beziehungsweise
105 px weggesprungen wäre.

Nur fühlte es sich in der Hand an, als scrolle die Seite von allein
(gemeldet am 24.12.2026, noch am selben Tag zurückgebaut) – denn alles
oberhalb wandert dabei sichtbar nach unten. Die Zahl war gut, die
Bedienung nicht.

**Beides zugleich geht nicht.** Schrumpft oberhalb der angeklickten Frage
etwas, muss sich entweder der Inhalt verschieben oder der Scrollstand.
Die Wahl fiel auf den Inhalt: Eine Bewegung, die man selbst ausgelöst
hat, überrascht weniger als eine, die die Seite ohne Zutun macht. Die
vorige klappt deshalb *animiert* zu, mit derselben Bewegung wie beim
Öffnen – der Boden gleitet, er springt nicht. Nachgemessen auf vier
Seiten, in beide Richtungen (Frage darüber wie darunter): Der Scrollstand
ändert sich beim Klick um **0 px**.

Zwei Messfallen dabei, beide schon einmal dagewesen: Ein `scrollTo` aus
der Fernsteuerung löst **keine** Scroll-Ereignisse aus, `auftritt.js`
blendet die Überschrift dann erst später ein und täuscht 22 px Versatz
vor (genau der Wert von `translate:0 22px`) – deshalb oben echte Gesten
über `Input.synthesizeScrollGesture`. Und ohne
`Network.setCacheDisabled` lief das **alte** `fragen.js` aus dem
Zwischenspeicher: Der erste Messdurchgang zeigte brav zwei offene
Fragen.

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

## Texte tauchen beim Scrollen auf

Überschriften, Augenbrauen, Einleitungen, der Text auf den Kacheln und
die Fragen steigen ein Stück herein und blenden dabei auf – dieselbe
Kurve wie die Hero-Zeilen, damit die Seite eine Handschrift hat.
Gesteuert von `js/auftritt.js`.

**Keine Unschärfe.** Sie war am 22.12.2026 kurz im Einsatz und wieder
raus: Weichgezeichnete Schrift liest sich schlecht, solange sie läuft,
und auf einem langsamen Gerät läuft sie lange.

**Der Ruhezustand ist der fertige.** Im Stylesheet steht der Text
sichtbar und am Platz; erst das Skript setzt `js-auftritt` auf `<html>`
und `auftritt` auf die Elemente. Ohne Skript und bei
`prefers-reduced-motion` steht einfach alles da – nachgemessen:
`js-auftritt=false`, `opacity: 1`.

**Zwei Anläufe am 22.12.2026 sind gescheitert, beide mit unsichtbarem
Text.** Das ist hier der einzige Fehler, der wirklich weh tut, deshalb
stehen beide Gründe hier:

`animation-timeline: view()` wäre die eleganteste Lösung und käme ohne
Skript aus. Es gibt sie aber erst ab Chrome 115, Safari 26 und Firefox
144 – wer sie nicht hat, sieht gar keinen Effekt. Genau das ist
passiert: Die Regel stand live und zeigte nichts.

Ein `IntersectionObserver` meldet nur Zustandswechsel. Springt ein
Element zwischen zwei Bildern vollständig vorbei – ein Schwung am Rad,
ein Sprung auf eine Sprungmarke –, bleibt sein Zustand von „nicht im
Bild" auf „nicht im Bild", und der Beobachter feuert nie. Gemessen:
Bei zügigem Scrollen blieben so 5 bis 17 von 22 Texten für immer
unsichtbar.

**Jetzt zählt die Lage, nicht ein Ereignis** – dasselbe Verfahren wie
beim Zähler der fünf Schritte. Und zwar auf drei Wegen, damit kein
einzelner stimmen muss:

| Weg | wann | wogegen |
|---|---|---|
| `requestAnimationFrame` bei `scroll` | jedes Bild | der Normalfall, flüssig |
| `setInterval` | alle 500 ms | ausgebremster Bildtakt, Hintergrund-Tab |
| harte Freigabe | nach 12 s | alles, was sonst noch übersehen wird |

Alle drei hören auf, sobald die Liste leer ist. Nachgemessen: nach dem
Scrollen über den Timer-Weg innerhalb von 1,2 s **0 von 22** unsichtbar
(bei 900 und 600 px Fensterhöhe), und ohne jedes Scrollen nach 13 s
ebenfalls **0 von 22**. Lieber ein Text, der ohne Effekt auftaucht, als
einer, den niemand je zu sehen bekommt.

Gestaffelt wird über `transition-delay`: Augenbraue, Überschrift und
Einleitung kommen nacheinander, ebenso die sechs Kacheln.

Im Kopfbereich läuft derselbe Auftritt, aber zeitgesteuert statt beim
Scrollen: Der Text fährt beim Laden herein (`zeile-herein`,
`text-auf`). Er sitzt nicht in einer `.kopfzeile` und ist von der
Scroll-Regel deshalb gar nicht erst betroffen.

`:root.ruhe` schaltet beides ab.

## Kopf, Kapsel und Menü

**Der Kopf klebt auf jeder Seite oben fest**, sobald man scrollt – auf
der Startseite mit `position:fixed`, auf den Unterseiten mit
`position:sticky`.

**Warum sticky und nicht fixed.** `sticky` lässt den Kopf im Fluss.
Nichts rutscht beim Laden um seine Höhe nach oben, und es braucht kein
Polster an `main`, das man bei jeder Schriftänderung nachziehen müsste.
Nachgemessen auf `/app/`, `/kontakt/` und `/impressum.html`: `h1`,
Brotkrume, Kapselposition und Seitenhöhe sind **auf das Pixel
dieselben** wie vorher – nur der Kopf fährt nicht mehr weg.

Die Startseite braucht `fixed`: Dort fängt die dunkle Tafel bei null an
und läuft hinter dem Kopf durch. Mit `sticky` stünde er darüber statt
darauf.

**Die Kapsel bleibt aus dem Fluss genommen** (`position:fixed`),
obwohl der Kopf jetzt klebt. Das ist kein Rest, sondern Absicht: Sie
ist 5 px höher als Marke und Aufruf, und zurück im Raster machte sie
den Kopf um diese 5 px höher – der ganze Seiteninhalt rutschte nach
unten (`h1` bei 292 statt 287).

**Kein Balken, keine Kapsel hinter der Marke.** Der Kopf bleibt
durchsichtig; beim Scrollen läuft Inhalt darunter durch, und die Marke
steht dann auf dem Text. Genau so macht es die Startseite seit jeher –
dort steht das Logo über den Leistungskacheln. Am 23.12.2026 hatte ich
der Marke dafür eine Kapsel gegeben; Feyza wollte das nicht, und das
ist stimmig: Entweder ein Balken, oder man nimmt es in Kauf.

Ohne JavaScript klebt der Kopf ebenfalls – vorher tat er das auf den
Unterseiten gar nicht, weil die Kapsel das allein über `js-menue`
erledigte.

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

**Beim Laden blitzte die Liste auf** (gemeldet und behoben am
24.12.2026). Die Ursache steckt in genau der Entscheidung, die das Menü
ohne JavaScript bedienbar macht: Es steht im HTML als offene Liste, und
erst `js/navigation.js` blendet sie aus. Das Skript lädt mit `defer`,
läuft also erst nach dem Parsen – und bis dahin stand die Liste da.

Gemessen, indem die Anfrage für `navigation.js` angehalten und genau in
diesem Fenster nachgesehen wurde:

| | `.menue` | Höhe |
|---|---|---|
| vorher | `display:block` | 450 px |
| nachher | `display:none` | 0 px |

Behoben wie beim Thema, das aus demselben Grund schon immer im `<head>`
steht: Der Schnipsel dort setzt `js-menue-zu` auf `<html>`, also vor dem
ersten Bild, und eine einzige Regel (`.js-menue-zu .menue{display:none}`)
hält die Liste zu. `navigation.js` nimmt die Klasse wieder ab, sobald es
`hidden` gesetzt hat.

**Dazu gehört zwingend ein Netz.** Käme `navigation.js` nicht an, bliebe
sonst ein Menü ohne Knopf zum Öffnen übrig – unsichtbar und unerreichbar,
der schlimmste denkbare Fehler. Darum hängt im `<head>` ein
`load`-Zuhörer, der die Klasse zurücknimmt, falls `navigation.js` bis
dahin nicht gelaufen ist; es setzt `js-menue`, daran ist das zu erkennen.
Mit blockiertem Skript geprüft: Die Liste steht wieder da, alle sieben
Punkte. Und ganz ohne JavaScript ändert sich gar nichts – der Schnipsel
läuft dann selbst nicht, die Liste ist 450 px hoch und statisch, der
Menüknopf bleibt verborgen.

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

## Der Fuß

Über die ganze Breite, nach einer Vorlage von Feyza vom 22.12.2026:
zwei weiche Verläufe über dem Fliederton, links das App-Symbol mit
einem Satz, dann zwei Spalten, rechts der Kurzcheck. Darunter ein
Strich, Jahr und Rechtsverweise.

**Das Symbol ist `img/favicon.svg`** – dasselbe, das im Browsertab
steht –, eingebunden als `<img>` und nicht inline: Es bringt seine
eigenen Farben mit (weißes Zeichen auf violettem Quadrat) und soll in
beiden Themen gleich aussehen. `alt=""`, weil „Allywerk" gleich
daneben steht. `width` und `height` stehen im Markup, sonst rutscht
beim Laden alles darunter nach oben, sobald das Bild eintrifft.

**Die Töne des Fußes stehen ausgeschrieben, nicht als `var()`.** Im
dunklen Thema liegt er auf `#1a1326` und damit tiefer als der
Grundton der Seite, damit er als Abschluss liest und nicht als
weiterer Abschnitt. Drei Blöcke wie überall: die Grundregel hell,
`prefers-color-scheme` für die Systemeinstellung (mit
`:not([data-theme="light"])`, damit die eigene Wahl gewinnt) und
`[data-theme="dark"]` für die eigene Wahl.

**Alle Adressen kommen aus dem Präfix zur Wurzel, nicht aus einem
führenden Schrägstrich.** In der Vorlage standen `/ueber/` und
`../img/favicon.svg` nebeneinander – das zweite wäre auf der
Startseite über die Wurzel hinausgelaufen. Hier gilt dieselbe Regel
wie im Menü: ein Präfix, und die Seite funktioniert auch, wenn sie
nicht im Wurzelverzeichnis liegt.

**`<footer>` wird jetzt als `<footer[^>]*>` gesucht.** `bauen2.py` und
`start.py` ersetzen den Fuß über einen regulären Ausdruck. Der stand
auf `<footer>` ohne Attribute – mit `<footer class="fuss">` hätte er
beim *nächsten* Lauf nichts mehr gefunden, und der Fuß wäre für immer
eingefroren, ohne Fehlermeldung. Zweimal hintereinander gebaut und
nachgezählt: 15 Seiten, kein doppelter Fuß, keiner ohne Klasse.

Gemessen auf `/app/`:

| | hell | dunkel |
|---|---|---|
| Marke / Spaltenüberschrift | 12,85:1 | 15,49:1 |
| Statistik-Knopf | 11,95:1 | 14,58:1 |
| Spaltenlinks / Claim / LinkedIn / Jahr | 5,79:1 | 8,14:1 |
| Links unter „Rechtliches" | 4,98:1 | 7,08:1 |

Die Spalte „Rechtliches" liegt über dem Zeichen in der Ecke, deshalb
dort 4,98 statt 5,79 – immer noch über 4,5.

**15 von 15** Zielen über 24 px (2.5.8) – die Spaltenlinks kommen mit
`padding-block:.15rem` auf 24,8 px. Kein waagerechter Überlauf bei
390 px; dort steht alles in einer Spalte.

**Das Zeichen gross und blass in der Ecke unten rechts**
(`.fuss::before`). Es hängt über den Rand hinaus; `overflow:hidden` an
`.fuss` schneidet es ab, zu sehen ist nur der Ausschnitt.
`pointer-events:none`, sonst fingen die 34 rem Fläche Klicks ab, die
den Rechtsverweisen darunter gelten.

`url()` im Stylesheet löst sich **gegen das Stylesheet** auf, nicht
gegen die Seite: `"../img/favicon.svg"` trifft aus `/css/stil.css`
heraus auf jeder Seite, egal wie tief sie liegt. Deshalb im CSS und
nicht als zweites `<img>` im Markup – so wird auch nichts vorgelesen.

Bei `opacity:.08` bleibt der Kontrast überall darüber: schlechtester
Wert **5,13:1** hell und **7,35:1** dunkel, gemessen genau in der Ecke,
wo das Zeichen hinter dem Text liegt.

**Maske statt Bild.** Zuerst lag dort `img/favicon.svg` als
`background`. Das App-Symbol ist aber ein deckendes violettes Quadrat
mit dem Zeichen darin: Im dunklen Thema verschwand das Quadrat im
Untergrund und sah richtig aus, im hellen lief seine Kante als klare
Linie quer durch den Kurzcheck-Block.

`img/zeichen.svg` ist derselbe Pfad **ohne** das Quadrat,
herausgezogen aus dem Favicon, mit einem eng um den Pfad gelegten
`viewBox` (gemessen über `getBBox()`: 92,5 / 172,8, 327 × 166,4). Er
wird als Maske geladen – die Farbe kommt aus `background` und ist
damit `var(--ink)`, in jedem Thema der Textton. Kein Quadrat, keine
Kante, und nichts, was je zum Untergrund passen müsste.
`-webkit-mask` steht davor, Chrome und Safari brauchen das Präfix
noch.

Das Seitenverhältnis ist das des Zeichens (332 zu 172), nicht 1:1 –
sonst ließe `contain` oben und unten Luft, und das Zeichen wäre
kleiner als die angegebene Breite.

**Nur rechts über den Rand**, rund ein Zehntel der Breite: Es soll
angeschnitten wirken und nicht wie eine verirrte Grafik mitten in der
Fläche. Mit `-6rem`/`-5rem` blieben von „aw" zwei Schwünge übrig, die
nichts mehr sagten. Unten steht es seit dem 22.12.2026 ein Stück
**über** der Kante (`bottom:1rem`) statt darunter.

**Vier gleichartige Spalten.** Die vierte hieß bis zum 22.12.2026
„Kurzcheck starten" und war eine Aufruftafel mit Knopf; jetzt heißt sie
**Rechtliches** und trägt, was vorher in der untersten Zeile stand:
Startseite, Impressum, Datenschutzerklärung und den Knopf für die
Statistik-Einstellung.

Der Knopf steht **außerhalb** der Liste. Er trägt `hidden`, bis
`js/statistik.js` ihn zeigt – als Listenpunkt bliebe solange ein leerer
Punkt samt Abstand stehen. Dass er trotz `display:inline-block`
versteckt bleibt, liegt an `[hidden]{display:none!important}` weiter
oben im Stylesheet; ohne jene Regel wäre er ab sofort immer sichtbar.

**LinkedIn steht unten rechts** (`.fuss__anderswo`), neben dem Jahr
und gleich neben dem schwebenden Nach-oben-Knopf – so wie im
Referenzbild (`agentur-pacemaker.de`), das Feyza am 23.12.2026
mitgebracht hat. Als Zeichen mit Text daneben; das Zeichen trägt
`aria-hidden`, weil der Text dasselbe sagt. Kontrast 5,79:1 hell und
8,14:1 dunkel.

Am 22.12.2026 war es dazwischen ein eigener schwebender Knopf unter
„Nach oben". Das war nicht gemeint.

**Der schwebende Block wird immer ersetzt, nicht nur ergänzt.** Beim
Zurückbauen behielten fünf Seiten – `index.html`, `/ueber/`,
`/kontakt/` und die beiden Rechtsseiten – den alten Knopf samt
LinkedIn, während die zehn erzeugten schon den neuen hatten:
`bauen2.py` fügte ihn nur ein, *wenn er fehlte*. Ein
Ergänzen-wenn-fehlt fällt genau dann auf die Nase, wenn sich der Block
ändert. Jetzt ersetzt der Ausdruck ihn bei jedem Lauf; zweimal
hintereinander gebaut und nachgezählt: 15 Seiten, je ein Block, keine
Reste.

**Der Nach-oben-Knopf ist ein Kreis**, 48 × 48 px, nur mit dem Pfeil –
nach dem Referenzbild. Das Wort „Nach oben" steht weiter im Markup und
wird nur vom Bildschirm genommen; ohne es hieße der Knopf für eine
Vorlesesoftware gar nichts. Rand **3,10:1** hell und **3,22:1** dunkel
(1.4.11 verlangt 3:1 für Bedienelemente), Pfeil 14,56:1 und 14,20:1.

Die Sonderregel für schmale Fenster ist damit weg: Sie machte den
Knopf unter 30 rem rund und nahm ihm das Wort – genau das, was jetzt
überall gilt.

**Er lag über dem LinkedIn-Verweis.** Er steht `position:fixed` unten
rechts im Fenster; unterhalb von rund 1304 px reicht er in die Bahn
hinein. Gemessen bei 1024 und 768 px lag er genau darauf – anklickbar
war dort der Knopf, nicht der Link. Eine Gasse von 4,5 rem in der
untersten Zeile räumt ihn weg (vorher 9,5, solange er eine 130 px
breite Pille war). Nachgemessen bei 1440, 1304, 1100, 1024, 768, 560
und 390 px: **keine Überschneidung mehr**.

**Keinen Verweis mit `href=""`.** Auf der Startseite wäre `%(p)s` ein
leerer Verweis auf die Seite selbst. Der Fuß macht es wie der Kopf: Dort
steht dann `#seitenanfang`.

**Das Portfolio ist von der ganzen Website verschwunden**, auf Feyzas
Wunsch vom 22.12.2026: aus dem Fuß, aus der Kontaktliste auf
`/kontakt/` und aus deren beiden Beschreibungen im `<head>`.

**Die Mailadresse ist nicht im Fuß.** Sie steht auf `/kontakt/`, im
Impressum und in der Datenschutzerklärung – seit dem Wegfall der
Kontakttafel aber nicht mehr auf der Startseite.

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

- **Freepik-Urheber klären.** Der Bildnachweis nennt „Bild von Freepik".
  Das stimmt, wenn die beiden Texturen vom Hausaccount stammen; stammen
  sie von einer einzelnen Urheberin oder einem einzelnen Urheber, muss
  deren Name dort stehen (bei bezahltem Zugang gar nichts). Die Dateien
  selbst geben nichts her – kein EXIF, kein XMP, kein IPTC, und das ZIP
  ist weg. Bleibt die Downloadliste im Freepik-Konto, die jede Datei mit
  Vorschaubild und Urheber führt; die beiden Titel, nach denen dort zu
  suchen ist, stehen unter „Das Kachelraster der Leistungen". Feyza hat
  am 24.12.2026 gesagt, dass der Zugang **nicht** bezahlt ist – die
  Nennung ist also Pflicht.
- **Schriftlizenzen erledigt (24.12.2026).** Atkinson Hyperlegible und
  IBM Plex Mono stehen unter der SIL Open Font License 1.1, die
  verlangt, dass jede Kopie den Lizenztext mitführt. Er liegt jetzt in
  `fonts/` neben den Dateien, dazu eine Übersicht in
  `fonts/LIESMICH.md` und ein Abschnitt „Schriften" im Impressum. Die
  Urheberangaben sind nicht abgeschrieben, sondern aus der
  Namenstabelle der `.woff2`-Dateien gelesen.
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

**Kontrast ist nicht nur Text auf Fläche, sondern auch Fläche auf
Fläche.** Im dunklen Thema liegen `--karte` (#231b30) und die Tünchung
`--lila` (#261d35) drei Werte auseinander. Jede Karte auf einem
getünchten Abschnitt verschwand damit darin:

- **Das Raster „Was dazugehört"** zeigte nur noch seine Haarlinien –
  gemeldet am 25.12.2026 für `/app/` und `/webdesign/`, es betraf alle
  acht Leistungsseiten. Nebenbei verschwanden auch die
  Zeichen-Plaketten: Sie sind `--lila` und lagen damit 10 Werte von der
  Karte entfernt.
- **Das Browserfenster auf `/barrierefreiheit/`** löste sich ganz auf.
  Es hat keinen Rand, nur einen Schatten – und ein Schatten trägt auf
  dunklem Grund nichts. Zu sehen blieben die drei Punkte und eine
  Trennlinie, die im Nichts hingen.

Beide bekommen im dunklen Thema auf getünchten Abschnitten `--grund`
(#17121f) als Fläche. Damit ist die Staffelung dieselbe wie im hellen
Thema, nur andersherum: Dort ist die Karte heller als der Abschnitt,
hier dunkler; die Linie liegt in beiden Fällen dazwischen. Abstand zum
Abschnitt jetzt 48 statt 3. Das Fenster bekommt zusätzlich eine Kante,
weil seine Leiste oben genau `--lila` ist und sonst weiter im Abschnitt
verschwände.

Nachgemessen im Feld: Titel 15,79:1, Text 8,30:1, Zeichen 13,75:1 –
alle besser als vorher, weil der Grund dunkler wurde.

**Zwei Kanten im violetten Band** (gemeldet am 25.12.2026 für den
Abschnitt „Was der Browser nicht kann" auf `/app/`). Beide sahen aus
wie ein Strich, waren aber Verschiedenes:

- **Eine waagerechte, echte Kante.** Der Lichtfleck in `.band::before`
  sitzt bei 28 % der Höhe und reicht mit seinem Radius 7 % *über* die
  Oberkante dieser Ebene hinaus – dort wurde er hart abgeschnitten.
  Nachgemessen ein Sprung von **1,47 von 255** bei y = 117, der größte
  im ganzen Band; 117 und nicht 143, weil die Ebene beim Scrollen um
  bis zu 26 px wandert. Eine Maske lässt sie jetzt an ihren Rändern
  auslaufen: größter waagerechter Sprung danach **0,23**.
- **Eine diagonale, die keine Kante ist.** Der Verlauf läuft über
  1792 px, aber nur über 44 Farbstufen (R 35 → 79): Jede Stufe wird ein
  rund 50 px breiter Streifen, bei 135 Grad liegen sie diagonal.
  Gemessen Sprünge von genau **1 von 255** – also die Quantisierung von
  acht Bit, kein Fehler im Stylesheet. Dagegen hilft kein weiterer
  Farbstopp, sondern Rauschen: `--koernung`, selbst gerechnet mit
  `feTurbulence`, 160 × 160 Punkte, grau, 3,5 % deckend. Gleichfarbige
  Nachbarpunkte fallen damit von **22,9 % auf 9,9 %**.

Das Rauschen hellt den Grund um knapp drei Stufen auf. Nachgemessen
kostet das beim Text 14,95:1 → 14,41:1 (weiß) und 11,19:1 → 10,78:1
(`--auf-violett-soft`) – beides weit über AA.

Gefunden wurde das mit einer Sonde, die auf jeder Seite jede gefärbte
Fläche mit dem Grund ihres **Abschnitts** vergleicht. Der erste Versuch
verglich mit dem nächstgelegenen gefärbten Vorfahren und übersah das
Raster komplett – dessen Felder liegen im Linien-Container, nicht im
Abschnitt. Übrig bleibt eine Stelle mit Abstand 10, die Hero-Tafel auf
der Startseite; sie trägt Sterne, Verlauf und Schleier und braucht
keine eigene Kante.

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
70 px hoch – nachgemessen 69; `scroll-padding-top` steht auf 5,5 rem
(88 px) und deckt ihn – sonst landete ein angesprungenes Ziel hinter dem
Kopf (WCAG 2.4.11). Wie das Menü im Einzelnen gebaut ist, steht unter
„Kopf, Kapsel und Menü".

**Eine Ausnahme: `#expertise` schlägt bündig an.** Dort ist das Ziel
kein Textanfang, sondern die Kante eines ganzen Abschnitts – und der
Versatz zeigte genau das, was verschwinden sollte. Der Pfeil „Weiter"
am Ende des Kopfbereichs sprang 112 px zu früh (88 px
`scroll-padding-top` plus 24 px `scroll-margin-top`), und dieser
Streifen des Kopfbereichs blieb oben stehen; gemeldet am 24.12.2026.
`#expertise{scroll-margin-top:-5.5rem}` hebt beides auf.

Die Sorge hinter dem alten Versatz war, die erste Kachelreihe könnte
hinter der schwebenden Kapsel landen. Nachgemessen ist davon nichts:

| Fenster | Sektionskante | erste Kachel | Kopf endet bei |
|---|---|---|---|
| 390 × 844 | 0 px | 220 px | 69 px |
| 1000 × 625 | 0 px | 270 px | 69 px |
| 1440 × 900 | 0 px | 442 px | 69 px |

Geprüft auch von unten: Der Fußzeilen-Verweis „Leistungen" landet
ebenfalls auf 0.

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

## Die Fehlerseite

`404.html` im Wurzelverzeichnis. GitHub Pages liefert sie bei jedem
fehlenden Pfad mit Status 404 aus; vorher kam dort die englische
Standardseite von GitHub.

**Jeder Verweis darin ist absolut.** Das ist keine Vorliebe, sondern
Pflicht: Die Datei wird unter *jeder* fehlenden Adresse ausgeliefert,
und die Adresse im Browser bleibt dabei die falsche. Unter
`/gibt/es/nicht/` zeigte ein relatives `css/stil.css` auf
`/gibt/es/nicht/css/stil.css` – die Seite käme ohne Stylesheet, ohne
Menü und mit lauter toten Verweisen. Deshalb steht sie in `bauen2.py`
mit dem Präfix `/` statt `./`.

Nachgemessen mit einem Server, der sich wie GitHub Pages verhält
(404.html bei fehlender Datei, Status 404), aufgerufen unter
`/gibt/es/nicht/`: Status 404, Stylesheet geladen, Hausschrift aktiv,
**37 Verweise, alle richtig aufgelöst** – bis auf `#inhalt` und
`#seitenanfang`, die absichtlich auf die Seite selbst zeigen. Kein
Querbalken, hell und dunkel geprüft.

**Zwei Skripte fehlen mit Absicht.** `js/auftritt.js` blendet Texte
beim Scrollen ein – auf einer Fehlerseite steht alles sofort da.
`js/statistik.js` fehlt, weil eine Einwilligungsfrage auf einer
Fehlerseite eine Zumutung wäre; ohne das Skript setzt die Seite
ohnehin nichts. Der Knopf „Statistik-Einstellung" im Fuß steht mit
`hidden` im Markup und wird nur von diesem Skript sichtbar – es bleibt
also kein Bedienelement stehen, das nichts tut.

**`pruef.py` kennt jetzt absolute Verweise.** Ein führender
Schrägstrich meint die Wurzel des Repos, nicht die der Festplatte;
sonst hätte der Prüfer bei jedem Verweis der Fehlerseite „Ziel fehlt"
gemeldet. 404.html steht in seiner Seitenliste.

## Drei Dinge, die man leicht kaputtmacht

**Die Tünchung der Abschnitte wird gerechnet, nicht eingetragen.** Sie
wechselt ab, und die Fragen am Ende tragen *immer* eine. Was
unmittelbar davor steht, darf deshalb keine haben – sonst stoßen zwei
getünchte Bänder aneinander und sehen aus wie ein einziges, doppelt
hohes.

Auf den meisten Seiten schiebt sich der Prozess dazwischen und fängt
das ab. Auf `/barrierefreiheit/` gibt es ihn nicht, und genau dort ist
es am 25.12.2026 passiert: Ein Abschnitt fiel weg, aus vier eigenen
Abschnitten wurden drei, die Parität kippte – „Umsetzung" und „Häufige
Fragen" standen beide getüncht untereinander. Seitdem korrigiert
`lange_seite()` den Versatz selbst:

    if not mit_prozess and (len(tabelle) - 1 + versatz) % 2:
        versatz = 1 - versatz

Eine Zahl von Hand hätte denselben Fehler beim nächsten Mal wieder
gemacht.

Die Dateien brauchen `<!doctype html>` und `<html lang="de">`. Beides
fehlte bis zum 22.11.2026 – das ist WCAG 3.1.1 auf Stufe A, der
Screenreader liest die Seite sonst auf Englisch vor.

Falls `index.html` je wieder als claude.ai-Artifact veröffentlicht
wird: Dort darf der Doctype **nicht** hinein, den setzt die
Artifact-Hülle selbst. Repo-Fassung und Artifact-Fassung laufen seit
dem 22.11.2026 auseinander; führend ist das Repo.
