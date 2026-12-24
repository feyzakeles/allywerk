# -*- coding: utf-8 -*-
# Baut die Leistungssektion auf der Startseite: Ueberschrift und
# Einstieg ueber der ganzen Breite, darunter sechs Kacheln in drei
# Spalten mal zwei Reihen.
#
# Die klebende Spalte links ist am 18.12.2026 gefallen. Sie kostete
# ein Drittel der Breite, und die Kacheln daneben wurden dadurch so
# schmal, dass auf einem Laptop die zweite Reihe nicht mehr ins Bild
# passte. Jetzt nimmt das Raster die ganze Bahn. Der Ablauf weiter
# unten behaelt seine Leiste - dort laeuft eine Liste durch, kein
# Raster, und der Zaehler daneben braucht den Platz.
#
# Fuenf Leistungen wie im Menue, dazu der Kurzcheck als sechste Kachel.
# Er faellt dort staerker auf, weil er die einzige Kachel mit
# Akzentrahmen und Beschriftung ist.
#
# CMS, UX/UI, SEO und Hosting haben hier keine eigene Kachel. Sie
# stehen als Abschnitt "Dazu gehoert" auf /webdesign/.
import io, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bauen import fuss

# ---------------------------------------------------------- Die Fragen
# Acht Stueck, in der Reihenfolge, in der sie im Gespraech kommen:
# erst der Preis, dann die Dauer, dann das Gesetz. Die Abgrenzung
# ("Was bekommen wir bei euch nicht?") steht bewusst mittendrin und
# nicht am Ende - sie stand seit dem 18.12.2026 nirgends mehr auf der
# Seite, seit der alte Abschnitt dafuer weggefallen ist.
#
# ACHTUNG: Diese Texte sind ein Entwurf und von Feyza nicht geprueft.
# Besonders die Frage zum BFSG: Das Datum stimmt, die Einordnung ist
# bewusst vorsichtig und verweist auf die Anwaltskanzlei. Nichts hier
# darf wie eine Rechtsauskunft klingen.
FRAGEN = [
 ('Was kostet eine Pr&uuml;fung?',
  '<p>Der <a href="barrierefreiheit/#kurzcheck">Kurzcheck</a> kostet nichts und braucht keine '
  'Anmeldung. Der Detail-Check kostet <strong>149&nbsp;&euro; einmalig</strong> f&uuml;r bis zu '
  'sechs Seiten: rund 100 Einzelpr&uuml;fungen, automatisch und von Hand, mit Bericht als PDF, '
  'einem Ma&szlig;nahmenplan nach Wirkung und Aufwand, einem halbst&uuml;ndigen Gespr&auml;ch '
  'und einer Nachkontrolle nach vier Wochen.</p>'
  '<p>Gr&ouml;&szlig;ere Vorhaben bekommen vorher ein Angebot mit festem Preis, festem Umfang und '
  'fester Seitenzahl. Keine &Uuml;berraschungen auf der Rechnung.</p>'),

 ('Wie lange dauert das?',
  '<p>Das h&auml;ngt davon ab, was es ist. Eine Pr&uuml;fung dauert von der Anfrage bis '
  'zur Nachpr&uuml;fung in der Regel <strong>zwei bis drei Wochen</strong>; eine neue '
  'Website je nach Umfang l&auml;nger. Wir sagen Ihnen die Spanne im Angebot, '
  'nicht erst hinterher.</p>'
  '<p>Das Ergebnis des Kurzchecks steht in Sekunden auf dem Bildschirm.</p>'),

 ('Muss meine Website barrierefrei sein?',
  '<p>Das Barrierefreiheitsst&auml;rkungsgesetz (BFSG) gilt seit dem <strong>28. Juni 2025</strong>. '
  'Es betrifft viele Angebote im elektronischen Gesch&auml;ftsverkehr &ndash; aber nicht jedes, und '
  'f&uuml;r Kleinstunternehmen gelten Ausnahmen.</p>'
  '<p>Wir sagen Ihnen, <strong>was technisch fehlt</strong>, gemessen nach WCAG 2.2 AA und '
  'EN&nbsp;301&nbsp;549. Ob und wie das Gesetz auf Ihr Unternehmen zutrifft, ist eine Rechtsfrage. '
  'Daf&uuml;r wenden Sie sich an eine Anwaltskanzlei: Diese Seite ist keine Rechtsberatung.</p>'),

 ('Reicht nicht ein Overlay-Werkzeug?',
  '<p>Nein. Ein Programm kann messen, ob ein Kontrast 4,5:1 erreicht. Es kann nicht beurteilen, ob '
  'ein Alternativtext das Bild beschreibt, ob die Reihenfolge des Fokus einen Sinn ergibt oder ob '
  'ein Formular verst&auml;ndlich sagt, was fehlt.</p>'
  '<p>Ein Overlay legt eine Schicht &uuml;ber die bestehende Seite, statt die Ursache zu beheben. '
  'Wer eine Zeile Code verkauft und Barrierefreiheit verspricht, verkauft eine Behauptung.</p>'),

 ('Was ist der Unterschied zwischen Kurzcheck und Detail-Check?',
  '<p>Der <strong>Kurzcheck</strong> liest acht Kernpunkte aus dem Quelltext Ihrer Startseite: '
  'Titel und Beschreibung, Sprache, Alternativtexte, &Uuml;berschriften, Kontraste, Darstellung auf '
  'dem Handy, Impressum und Datenschutzerkl&auml;rung. Er sagt Ihnen, ob sich eine Pr&uuml;fung '
  'lohnt.</p>'
  '<p>Der <strong>Detail-Check</strong> ist die Pr&uuml;fung selbst: rund 100 Einzelpr&uuml;fungen '
  'auf sechs Seiten, dazu Bedienung nur mit der Tastatur, Reihenfolge des Fokus, Screenreader und '
  'Bedienung mit dem Finger. Das kann kein Werkzeug, das macht ein Mensch.</p>'),

 ('Was bekommen wir bei euch <em>nicht</em>?',
  '<p>Google-Anzeigen und Overlay-Kn&ouml;pfe, die Barrierefreiheit nur '
  'behaupten. Auch keine Versprechen auf Platz eins bei Google und keine gekauften Verlinkungen.</p>'
  '<p>Und <strong>kein Logo und kein Erscheinungsbild von Grund auf</strong>. Wir gestalten '
  'Websites, keine Marken. Haben Sie schon eine, arbeiten wir mit Ihren Farben, Ihren Bildern '
  'und Ihrer Sprache; haben Sie noch keine, legen wir Farben und Schrift f&uuml;r die Website '
  'gemeinsam fest &ndash; auf Kontrast gepr&uuml;ft, bevor sie irgendwo landen.</p>'
  '<p>Wir entwerfen, bauen und betreuen &ndash; von Leuten, die den Code selbst '
  'schreiben. Was wir nicht k&ouml;nnen, sagen wir, statt es zu verkaufen.</p>'),

 ('K&ouml;nnt ihr an unserer bestehenden Seite arbeiten?',
  '<p>Ja. Wir beheben die Befunde direkt in Ihrem System, WordPress eingeschlossen, und pr&uuml;fen '
  'am Ende nach. Am Schluss steht schwarz auf wei&szlig;, was jetzt erf&uuml;llt ist und was '
  'nicht.</p>'
  '<p>Steckt das Problem im Fundament &ndash; ein Baukasten, der zug&auml;ngliche Seiten gar nicht '
  'ausgeben kann &ndash;, sagen wir das und bauen lieber neu, statt teuer um etwas '
  'herumzuarbeiten, das nicht tragen kann.</p>'),

 ('Wem geh&ouml;ren Domain und Hosting?',
  '<p>Ihnen. Beides l&auml;uft auf Ihren Namen, nicht auf unseren, und der Quelltext geh&ouml;rt '
  'Ihnen. Wenn Sie morgen jemand anderen beauftragen, nehmen Sie alles mit.</p>'),
]

# Ohne JavaScript steht jede Antwort offen da: eine Ueberschrift, ein
# Text. Erst js/fragen.js macht aus der Ueberschrift einen Knopf und
# klappt die Antworten zu. Ein Knopf, der ohne Skript nichts tut, waere
# schlimmer als keiner - deshalb steht hier keiner im HTML.
FRAGE = '''        <div class="frage">
          <h3 class="frage__kopf" id="f-%(nr)d">%(titel)s</h3>
          <div class="frage__fach" id="a-%(nr)d">
            <div class="frage__inhalt">
%(text)s
            </div>
          </div>
        </div>'''


def frage(nr, titel, text):
    # Die Absaetze stehen in der Tabelle als eine Zeichenkette. Hier
    # werden sie wieder auseinandergenommen, damit im HTML jeder auf
    # seiner eigenen Zeile steht - sonst waere der Quelltext der
    # Startseite eine einzige lange Zeile.
    zeilen = "\n".join("              " + t + "</p>"
                       for t in text.split("</p>") if t.strip())
    return FRAGE % dict(nr=nr, titel=titel, text=zeilen)


# Derselbe Aufbau wie der FAQ-Abschnitt auf allen anderen Seiten
# (FRAGEN_V in bauen.py): Ueberschrift mittig, darunter eine Spalte.
# Vorher stand hier die klebende Leiste wie beim Ablauf darueber - links
# Ueberschrift und ein Knopf "Frage stellen", rechts die Fragen. Feyza
# wollte am 24.12.2026 ueberall dasselbe; der Knopf ist damit weg, weil
# ihn die anderen Seiten auch nicht haben. Der Satz darueber ruft
# weiterhin zum Schreiben auf, und der Schlussabschnitt tut es mit Knopf.
FRAGEN_ABSCHNITT = '''<section class="abschnitt abschnitt--tint" id="fragen" aria-labelledby="t-fragen">
    <div class="bahn">
      <div class="kopfzeile kopfzeile--mitte">
        <span class="augenbraue">FAQ</span>
        <h2 id="t-fragen">Was uns oft gefragt wird</h2>
        <p>Steht Ihre Frage nicht dabei? Schreiben Sie uns &ndash; wir antworten auch dann,
           wenn am Ende kein Auftrag daraus wird.</p>
      </div>

      <div class="fragen fragen--breit">
%(fragen)s
      </div>
    </div>
  </section>'''


# (Nummer, Kuerzel, Textur a/b, Titel, Ziel, Zeile, Beschriftung oder None)
#
# Drei Spalten mal zwei Reihen, und in der unteren rechten Ecke jeder
# Kachel ist ein Kreis ausgespart, in dem der Pfeil sitzt - nach einem
# Entwurf, den Feyza am 22.12.2026 mitgebracht hat, und dem Vorbild
# dribbble.com/shots/23564415. Die waagerechte Spur davor ist damit
# wieder weg: Im Raster sind alle sechs zu sehen, auch der Kurzcheck.
KACHELN = [
 ('01', 'webdesign', 'a', 'Webdesign', 'webdesign/',
  'Neu gebaut, zug&auml;nglich von der ersten Zeile an. Inklusive CMS, UX/UI, Hosting und SEO.',
  None),
 ('02', 'barriere', 'b', 'Barrierefreiheit', 'barrierefreiheit/',
  'Pr&uuml;fen, beheben, nachpr&uuml;fen nach WCAG 2.2 AA und BFSG.', None),
 ('03', 'app', 'a', 'App-Entwicklung', 'app/',
  'Wenn eine Website nicht reicht.', None),
 ('04', 'ki', 'b', 'KI &amp; Automatisierung', 'ki-automatisierung/',
  'Pr&uuml;fungen und Abl&auml;ufe, die mitlaufen.', None),
 ('05', 'social', 'a', 'Social Media', 'social-media/',
  'Mit Alternativtext und Untertiteln.', None),
 ('06', 'check', 'b', 'Kurzcheck', 'barrierefreiheit/#kurzcheck',
  'Bestehende Website schnell auf die wichtigsten Barrieren pr&uuml;fen lassen.',
  'kostenlos'),
]

# Die ganze Kachel ist der Verweis - ein <a>, kein Kasten mit einem Link
# darin. Der Pfeil steht ausserhalb der Flaeche, weil die Flaeche an
# seiner Stelle ausgespart ist (mask-image, siehe stil.css). Textur,
# Schleier und Pfeil tragen aria-hidden; die Ziffer ebenfalls, denn die
# Liste zaehlt schon.
KACHEL = '''            <li class="kachel kachel--%(ton)s">
              <a class="kachel__ruf" href="%(ziel)s">
                <span class="kachel__flaeche">
                  <picture class="kachel__bild" aria-hidden="true">
                    <source srcset="img/textur-%(textur)s.webp" type="image/webp">
                    <img src="img/textur-%(textur)s.jpg" alt="" loading="lazy" decoding="async">
                  </picture>
                  <span class="kachel__schleier" aria-hidden="true"></span>
                  <span class="kachel__inhalt">
                    <span class="kachel__zahl" aria-hidden="true">%(nr)s%(marke)s</span>
                    <span class="kachel__wort">
                      <strong class="kachel__titel">%(titel)s</strong>
                      <span class="kachel__zeile">%(zeile)s</span>
                    </span>
                  </span>
                </span>
                <span class="kachel__pfeil" aria-hidden="true">
                  <svg viewBox="0 0 24 24"><path d="M7 17 17 7M8.5 7H17v8.5"/></svg>
                </span>
              </a>
            </li>'''

MARKE = ' <span aria-hidden="true">&middot;</span> %s'


def kachel(nr, ton, textur, titel, ziel, zeile, marke):
    return KACHEL % dict(nr=nr, ton=ton, textur=textur, titel=titel, ziel=ziel,
                         zeile=zeile, marke=(MARKE % marke) if marke else '')


# Die Buehne. Ohne js/buehne.js sind .buehne und .buehne__fenster zwei
# gewoehnliche Kaesten ohne eigene Masse, und das Raster steht darin wie
# bisher. Stand und Spur zeigen nur, wo man auf der Buehne ist - sie
# tragen aria-hidden, denn die Liste zaehlt schon, und ohne Buehne sind
# sie ausgeblendet.
ABSCHNITT = '''<section class="abschnitt abschnitt--tint abschnitt--kacheln" id="expertise" aria-labelledby="t-expertise">
    <div class="bahn">
      <div class="kopfzeile">
        <span class="augenbraue">Expertise</span>
        <h2 id="t-expertise">Was wir f&uuml;r Sie machen</h2>
      </div>
    </div>

    <div class="buehne">
      <div class="buehne__fenster">
        <div class="bahn">
          <ol class="kachelwand">
%(kacheln)s
          </ol>
        </div>

        <p class="buehne__stand" aria-hidden="true">
          <span class="buehne__nr">01</span> / %(anzahl)s
        </p>
        <div class="buehne__spur" aria-hidden="true">
          <span class="buehne__balken"></span>
        </div>
      </div>
    </div>
  </section>'''


p = 'index.html'
s = io.open(p, encoding='utf-8').read()

neu = ABSCHNITT % dict(kacheln='\n'.join(kachel(*k) for k in KACHELN),
                       anzahl='%02d' % len(KACHELN))
alt = re.search(r'<section class="abschnitt[^"]*" id="expertise".*?\n  </section>',
                s, re.S).group(0)
s = s.replace(alt, neu)

# ------------------------------------------------- Der Fragenabschnitt
# Steht zwischen dem Ablauf und der Kontakttafel: Wer bis hierher
# gelesen hat, weiss, was wir machen und wie es ablaeuft - jetzt kommen
# die Fragen, die davor noch offen waren.
fragen = FRAGEN_ABSCHNITT % dict(
    fragen='\n'.join(frage(i + 1, t, a) for i, (t, a) in enumerate(FRAGEN)))

if 'id="fragen"' in s:
    alt_f = re.search(r'<section class="abschnitt[^"]*" id="fragen".*?\n  </section>',
                      s, re.S).group(0)
    s = s.replace(alt_f, fragen)
else:
    s = s.replace('  <div class="schwebe">', fragen + '\n\n  <div class="schwebe">', 1)

# Ohne dieses Skript bleibt alles lesbar - deshalb steht es unten und
# traegt defer, wie die uebrigen.
if 'js/auftritt.js' not in s:
    s = s.replace('<script src="js/leiste.js" defer></script>',
                  '<script src="js/leiste.js" defer></script>\n'
                  '<script src="js/auftritt.js" defer></script>', 1)
if 'js/fragen.js' not in s:
    s = s.replace('<script src="js/leiste.js" defer></script>',
                  '<script src="js/leiste.js" defer></script>\n'
                  '<script src="js/fragen.js" defer></script>', 1)
if 'js/buehne.js' not in s:
    s = s.replace('<script src="js/leiste.js" defer></script>',
                  '<script src="js/leiste.js" defer></script>\n'
                  '<script src="js/buehne.js" defer></script>', 1)

s = re.sub(r'<footer[^>]*>.*?</footer>', lambda m: fuss(''), s, count=1, flags=re.S)
io.open(p, 'w', encoding='utf-8').write(s)
print('Startseite: %d Kacheln im Raster, %d Fragen' % (len(KACHELN), len(FRAGEN)))
