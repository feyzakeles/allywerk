# -*- coding: utf-8 -*-
# Baut die Leistungssektion auf der Startseite: links eine Spalte, die
# beim Scrollen stehen bleibt (Ueberschrift und Einstieg), rechts ein
# Raster aus sechs Kacheln, zwei Spalten mal drei Reihen.
#
# Dieselbe klebende Leiste wie beim Ablauf weiter unten - bewusst
# dieselben Klassen (.leiste/.leiste__fest), damit es eine Regel gibt
# und nicht zwei, die auseinanderlaufen.
#
# Fuenf Leistungen wie im Menue, dazu der Kurzcheck als sechste Kachel.
# Er stand bis zum 18.12.2026 als eigener Kasten in der linken Spalte;
# im Raster faellt er staerker auf, weil er dort die einzige Kachel mit
# Akzentrahmen und Beschriftung ist.
#
# CMS, UX/UI, SEO und Hosting haben hier keine eigene Kachel. Sie
# stehen als Abschnitt "Dazu gehoert" auf /webdesign/.
import io, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bauen import fuss

EINSTIEG = ('F&uuml;nf Leistungen, die wir selbst erbringen &ndash; vom ersten Entwurf '
            'bis zum Beitrag im Feed. Dazu der Kurzcheck, kostenlos und ohne Anmeldung. '
            'Was zu einer Website sonst noch geh&ouml;rt, steht auf der Seite dahinter.')

# (Nummer, Kuerzel, Titel, Ziel, Zeile, Beschriftung oder None)
KACHELN = [
 ('01', 'webdesign', 'Webdesign', 'webdesign/',
  'Neu gebaut, zug&auml;nglich von der ersten Zeile an. Inklusive CMS, UX/UI, Hosting und SEO.',
  None),
 ('02', 'barriere', 'Barrierefreiheit', 'barrierefreiheit/',
  'Pr&uuml;fen, beheben, nachpr&uuml;fen nach WCAG 2.2 AA und BFSG.',
  None),
 ('03', 'app', 'App-Entwicklung', 'app/',
  'Wenn eine Website nicht reicht.',
  None),
 ('04', 'ki', 'KI &amp; Automatisierung', 'ki-automatisierung/',
  'Pr&uuml;fungen und Abl&auml;ufe, die mitlaufen.',
  None),
 ('05', 'social', 'Social Media', 'social-media/',
  'Mit Alternativtext und Untertiteln.',
  None),
 ('06', 'check', 'Kurzcheck', 'barrierefreiheit/#kurzcheck',
  'Bestehende Website schnell auf die wichtigsten Barrieren pr&uuml;fen lassen &ndash; '
  'unabh&auml;ngig von einem kompletten Relaunch.',
  'Sonder-Service <span aria-hidden="true">&middot;</span> kostenlos'),
]

# Zwei Lagen vor dem Text: die Textur, die je Kachel gedreht oder
# gespiegelt wird, und darueber der Leseschleier, der das nie wird.
# Beide tragen aria-hidden - sie sind Flaeche, kein Inhalt.
# Die Ziffer traegt es ebenfalls: Das <ol> zaehlt bereits, und
# "null eins eins Webdesign" waere die Zahl zweimal.
KACHEL = '''          <li class="kachel kachel--%(ton)s">
            <span class="kachel__bild" aria-hidden="true"></span>
            <span class="kachel__schleier" aria-hidden="true"></span>
            <span class="kachel__zahl" aria-hidden="true">%(nr)s</span>
%(marke)s            <h3 class="kachel__titel"><a href="%(ziel)s">%(titel)s</a></h3>
            <p class="kachel__zeile">%(zeile)s</p>
          </li>'''

MARKE = '            <p class="kachel__marke">%s</p>\n'


def kachel(nr, ton, titel, ziel, zeile, marke):
    return KACHEL % dict(nr=nr, ton=ton, titel=titel, ziel=ziel, zeile=zeile,
                         marke=(MARKE % marke) if marke else '')


ABSCHNITT = '''<section class="abschnitt abschnitt--tint" id="expertise" aria-labelledby="t-expertise">
    <div class="bahn">
      <!-- Links bleibt stehen, rechts laeuft durch - dieselbe Leiste wie
           beim Ablauf. Unter 60 rem Breite stehen beide Spalten einfach
           untereinander, unter 48 rem auch die Kacheln. Nichts hier
           klappt auf oder zu: Eine fruehere Fassung tat das und liess
           beim Scrollen den Boden wandern. -->
      <div class="leiste">
        <div class="leiste__fest">
          <div class="kopfzeile">
            <span class="augenbraue">Expertise</span>
            <h2 id="t-expertise">Was wir f&uuml;r Sie machen</h2>
            <p>%(einstieg)s</p>
          </div>
        </div>

        <ol class="kachelwand">
%(kacheln)s
        </ol>
      </div>
    </div>
  </section>'''


p = 'index.html'
s = io.open(p, encoding='utf-8').read()

neu = ABSCHNITT % dict(einstieg=EINSTIEG,
                       kacheln='\n'.join(kachel(*k) for k in KACHELN))
alt = re.search(r'<section class="abschnitt[^"]*" id="expertise".*?\n  </section>',
                s, re.S).group(0)
s = s.replace(alt, neu)

s = re.sub(r'<footer>.*?</footer>', lambda m: fuss(''), s, count=1, flags=re.S)
io.open(p, 'w', encoding='utf-8').write(s)
print('Startseite: %d Kacheln im Raster' % len(KACHELN))
