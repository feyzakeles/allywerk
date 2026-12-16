# Allywerk – Website

Die Website von Allywerk, veröffentlicht über GitHub Pages auf
https://allywerk.de

## Aufbau

    index.html          die Startseite
    ueber/              Über mich, mit Personenkarte und Prüfweise
    leistungen/         Übersicht: elf Karten in vier Gruppen
    kontakt/            alle Wege zu Feyza
    webdesign/          vier Abschnitte: Webdesign, Kurzcheck,
                        Barrierefreiheit, Umsetzung
    barrierefreiheit/   nur noch Weiterleitung auf /webdesign/#…
    umsetzung/          nur noch Weiterleitung auf /webdesign/#…
    cms/                ab hier je eine Seite pro Leistung, Inhalte in
    ux-ui/              bauskripte/dienste.py, gebaut mit bauen.py
    hosting/
    seo/
    social-media/
    texte-und-bilder/
    ki-automatisierung/
    impressum.html      Impressum nach § 5 DDG
    datenschutz.html    Datenschutzerklärung
    css/stil.css        Schriften, Farben, Abstände
    js/navigation.js    Bereichsmarkierung, Schublade und Leistungen-Feld
    img/                Logo (hell und dunkel) und Favicon
    fonts/              die beiden Schriften, mitgeliefert
    CNAME               die Domain für GitHub Pages
    check/index.html    kostenloser Kurzcheck für Interessenten
    worker/kurzcheck.js Prüfdienst für Cloudflare – gehört NICHT auf die Website
    js/fremd/           jsPDF, mitgeliefert statt von einem CDN geladen
    sitemap.xml         13 URLs – ohne die beiden Weiterleitungen,
                        ohne Impressum und Datenschutz (noindex)
    robots.txt          verweist auf die Sitemap
    .htaccess           nur für den Fall eines Umzugs auf Apache-Webspace

Kein Baukasten, keine Abhängigkeiten. JavaScript steckt nur in
`js/navigation.js`: Bereichsmarkierung, Menü-Schublade und das
Leistungen-Feld im Kopf. Ohne die Datei funktioniert alles andere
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
  die Startseite, mit Sprungmarke als `./#ueber`. Vorher stand dort
  `index.html#…`, und genau das landete in der Adresse.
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

Seit dem 16.12.2026 gibt es eine zweite Inhaltsseite: `/leistungen/`
mit neun Sprungmarken (`#kurzcheck`, `#check`, `#umsetzung`, `#cms`,
`#uxui`, `#hosting`, `#seo`, `#social`, `#content`).
Am selben Tag kamen `/ueber/` und `/kontakt/` dazu: Feyza wollte, dass
kein Menüpunkt mehr auf die Startseite zurückspringt, so wie bei
pinienmedia.de. Auf der Startseite steht von „Über mich“ seither nur
noch ein Anreißer mit Link; die Personenkarte und das dunkle Band
(„Automatisch finde ich nicht alles“) sind nach `/ueber/` gewandert.
Die Kontakttafel bleibt als Abschluss der Startseite stehen – sie ist
der kürzeste Weg zur Anfrage –, hat aber zusätzlich einen Link auf
`/kontakt/`. Ablauf, Kurzcheck-Einstieg, Grenzen und „Diese Seite“
stehen vorerst unverändert darunter und warten auf Feyzas
Entscheidung.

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
- `bauskripte/nav.py` – der Navigationsblock, aus einem Präfix gebaut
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

## Das Leistungen-Feld im Kopf

Die Navigation hat drei Punkte: Über mich (`/ueber/`), Leistungen und
Kontakt (`/kontakt/`) – alle drei führen auf eigene Seiten, keiner
springt mehr in einen Abschnitt der Startseite. Hinter
„Leistungen“ klappt ein Feld mit drei Spalten auf (Web & App ·
Marketing · KI) und einem Balken „Alle Leistungen“ darunter. Die
Punkte darin führen auf eigene Seiten, nicht mehr auf Sprungmarken. Vorbild ist
pinienmedia.de.

**Überschriftenstufen:** Auf `/ueber/` ist die Bereichsüberschrift die
`h1`, die Personenkarte darunter deshalb eine `h2` – auf der
Startseite war sie eine `h3` unter der Bereichs-`h2`. Genau der
Stufensprung, vor dem der Abschnitt oben warnt; `.person h2,.person h3`
hält beide gleich aussehend.

- **Im HTML steht ein Link** auf `/leistungen/`, daneben ein
  versteckter Pfeilknopf. **Das Skript verschmilzt beide zu einem
  echten `<button>`** – ein Klick klappt dann auf, statt zu springen
  (so wollte Feyza es am 16.12.2026). Ohne JavaScript bleibt der Link
  stehen und führt wie bisher auf die Seite; auf die Übersicht kommt
  man sonst über den Balken im Feld.
- **Ein `<button>`, kein Link mit `role="button"`.** Nur so stimmen
  Leertaste und Screenreader-Ausgabe von allein.
- **Aufgeklappt wird per Klick, nicht beim Überfahren mit der Maus.**
  Ein Menü, das nur auf Hover reagiert, ist für Touch und Tastatur
  kaputt. Esc schließt und gibt den Fokus an den Knopf zurück, ein
  Klick daneben schließt ebenfalls (WCAG 1.4.13).

Auf dem Handy ist dasselbe Feld keine schwebende Fläche, sondern eine
eingerückte Unterliste in der Schublade. Das Skript fragt dafür
`getComputedStyle(feld).position` ab, statt die Breite zu raten – wer
den Haltepunkt in `css/stil.css` verschiebt, muss nichts im Skript
nachziehen.

**Zwei Fallen, beide schon hineingetappt:**

- Das Feld richtet sich an `.kopf` aus, nicht am Menüpunkt. Ein
  `position:relative` auf `.nav-aus` macht es sofort schmal und schief.
- Die Kopfzeilen-Regeln heißen seit dem Umbau `.kopf .nav-haupt > li > a`
  statt `.kopf nav a` – das ist eine Klasse mehr. Damit gewannen sie
  plötzlich gegen `.js-nav .schublade a`, und die Zeilen der Schublade
  wurden fett. Deshalb steht in den Schubladen-Regeln jetzt `.kopf` mit
  drin. Wer dort etwas ändert, muss die Spezifität nachrechnen.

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

## Kurzcheck auf /check

Acht Kernpunkte an einer fremden Startseite: Sprache, Titel, Beschreibung,
Alternativtexte, Überschriftenstruktur, Formularbeschriftungen,
Pflichtangaben, HTTPS. Ampel auf der Seite, PDF zum Mitnehmen, darunter
der Hinweis auf den Detail-Check für 149 €.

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

Unter 34 rem rutscht die Navigation in eine eigene Zeile, unter 30 rem
schrumpft der Nach-oben-Knopf auf einen runden Pfeil.

**Menü-Schublade bis 34 rem (544 px).** Darüber stehen alle fünf Links
offen im Kopf, darunter fährt eine Schublade von links über die Seite –
runder Knopf links, Schublade mit Markenkopf und Schließen-Knopf,
Symbol plus Text je Eintrag, darunter Impressum und Datenschutz,
dahinter die Seite abgedunkelt. Der Kopf ist dadurch auf jeder Breite
66 bis 67 px hoch.

Eine Schublade über der Seite ist ein Dialog. Das sind die Stellen, an
denen so etwas üblicherweise durch eine Prüfung fällt:

- Der Knopf steht mit `hidden` im HTML und wird erst von
  `js/navigation.js` freigeschaltet, das dazu `js-nav` auf `<html>` setzt.
  **Ohne JavaScript bleibt die Navigation als normale Leiste sichtbar.**
- Zugeklappt `visibility:hidden` – das nimmt die Links aus Tabulatorlauf
  und Screenreader und lässt die Bewegung trotzdem zu. Nur verschieben
  würde beides nicht tun.
- **`visibility` schaltet beim Öffnen sofort um, beim Schließen erst nach
  der Fahrt** (`transition:… visibility 0s linear .25s`). Ohne das steht
  die Schublade im Moment des `focus()` noch auf `hidden`, und ein Fokus
  auf etwas Unsichtbares verpufft wirkungslos.
- Beim Öffnen springt der Fokus auf den Schließen-Knopf und **bleibt in
  der Schublade** – Tab und Shift+Tab laufen im Kreis.
- Esc schließt und gibt den Fokus an den Knopf zurück. Klick auf den
  Schleier schließt, Klick auf einen Link auch.
- **`focus()` immer mit `{preventScroll:true}`.** Ohne das scrollt der
  Browser den frisch fokussierten Knopf in den Blick, und die Seite
  springt beim Schließen 434 px nach oben. Gemessen: `knopf.focus()`
  bringt scrollY von 1200 auf 766, mit `preventScroll` bleibt es bei
  1200. Der Schließen-Knopf in der Schublade macht das nicht, der liegt
  fest im Fenster – es trifft nur den Hamburger im Seitenfluss.
- `document.body.style.overflow` sperrt die Seite dahinter.
- `prefers-reduced-motion` schaltet die Fahrt ab.
- Trefferflächen: Knopf 44 × 44, Einträge mindestens 48 px hoch.

Geprüft mit 27 Einzelprüfungen und axe über drei Seiten × hell/dunkel ×
zugeklappt/offen × 320/390/1280 px: 24 Kombinationen, keine Verstöße.

**Vorsicht bei der Spezifität.** `.kopf nav ul` wiegt schwerer als eine
einzelne Klasse. Deshalb steht die Regel für `.schublade__zweit` als
`.kopf nav ul.schublade__zweit` da – sonst stehen Impressum und
Datenschutz auch auf dem Desktop in der Leiste. Und `.schublade__icon`
ist auf dem Desktop ausgeblendet, sonst wachsen die SVGs ungebremst und
machen den Kopf doppelt so hoch.

**Das Logo sitzt auf dem Handy mittig.** Dafür ist `.kopf .bahn` dort ein
Raster aus drei Spalten – Knopf, Logo, Leerraum. Die dritte Spalte ist
leer und sieht überflüssig aus, hält aber die Mitte: ohne sie säße das
Logo nur rechts neben dem Knopf.

**Impressum und Datenschutz stehen nur in der Fußzeile.** Sie waren eine
Zeit lang auch in der Schublade – auf dem Handy also doppelt. Die
Fußzeile ist der Ort, an dem Leute danach suchen, und sie ist auf jeder
Breite da.

**Alle Abschnittsköpfe sind mittig** (`kopfzeile--mitte`), der Text in
den Karten darunter linksbündig. Vorher war die Hälfte der Köpfe links,
die andere mittig – auf dem Handy fiel das sofort auf. Wer einen
Abschnitt ergänzt, nimmt `kopfzeile--mitte`.

**Alle drei Seiten tragen denselben Kopf.** Wer die Navigation ändert,
ändert sie in `index.html`, `impressum.html` und `datenschutz.html`.

## Zwei Dinge, die man leicht kaputtmacht

Die Dateien brauchen `<!doctype html>` und `<html lang="de">`. Beides
fehlte bis zum 22.11.2026 – das ist WCAG 3.1.1 auf Stufe A, der
Screenreader liest die Seite sonst auf Englisch vor.

Falls `index.html` je wieder als claude.ai-Artifact veröffentlicht
wird: Dort darf der Doctype **nicht** hinein, den setzt die
Artifact-Hülle selbst. Repo-Fassung und Artifact-Fassung laufen seit
dem 22.11.2026 auseinander; führend ist das Repo.
