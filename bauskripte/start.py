# -*- coding: utf-8 -*-
# Baut die Leistungssektion auf der Startseite: links eine Spalte, die
# beim Scrollen stehen bleibt (Ueberschrift, Einstieg, Kurzcheck),
# rechts fuenf Karten.
#
# Dieselbe klebende Leiste wie beim Ablauf weiter unten - bewusst
# dieselben Klassen (.leiste/.leiste__fest), damit es eine Regel gibt
# und nicht zwei, die auseinanderlaufen.
#
# Die fuenf sind dieselben wie im Menue - nicht zufaellig, sondern weil
# beide dieselbe Entscheidung abbilden: Das sind die Leistungen. CMS,
# UX/UI, SEO und Hosting stehen seit dem 18.12.2026 nicht mehr als
# eigene Zeilen hier, sondern als Abschnitt "Dazu gehoert" auf
# /webdesign/. Vorher waren es acht Zeilen zum Aufklappen.
#
# Der Kurzcheck steht bewusst daneben und nicht in der Reihe: Er ist
# kostenlos und ein Einstieg, keine Leistung, die man beauftragt.
import io, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bauen import fuss

EINSTIEG = ('F&uuml;nf Leistungen, die wir selbst erbringen &ndash; vom ersten Entwurf '
            'bis zum Beitrag im Feed. Was zu einer Website sonst noch geh&ouml;rt, '
            'steht auf der Seite dahinter, nicht als eigener Punkt in dieser Liste.')

SONDER = dict(
  marke='Sonder-Service',
  zusatz='kostenlos',
  titel='Kurzcheck',
  text='Bestehende Website schnell auf die wichtigsten Barrieren pr&uuml;fen lassen &ndash; '
       'unabh&auml;ngig von einem kompletten Relaunch.',
  ziel='barrierefreiheit/#kurzcheck',
  wort='Kurzcheck starten')

# (Nummer, Kuerzel fuer die Farben, Titel, Ziel, Zeile)
KARTEN = [
 ('01', 'webdesign', 'Webdesign', 'webdesign/',
  'Neu gebaut, zug&auml;nglich von der ersten Zeile an. '
  'Inklusive CMS, UX/UI, Hosting und SEO.'),
 ('02', 'barriere', 'Barrierefreiheit', 'barrierefreiheit/',
  'Pr&uuml;fen, beheben, nachpr&uuml;fen nach WCAG 2.2 AA und BFSG.'),
 ('03', 'app', 'App-Entwicklung', 'app/',
  'Wenn eine Website nicht reicht.'),
 ('04', 'ki', 'KI &amp; Automatisierung', 'ki-automatisierung/',
  'Pr&uuml;fungen und Abl&auml;ufe, die mitlaufen.'),
 ('05', 'social', 'Social Media', 'social-media/',
  'Mit Alternativtext und Untertiteln.'),
]

# Die Ziffer traegt aria-hidden: Das <ol> zaehlt bereits, und
# "null eins eins Webdesign" waere die Zahl zweimal.
KARTE = '''          <li class="karte karte--%(ton)s">
            <span class="karte__grund" aria-hidden="true"></span>
            <span class="karte__zahl" aria-hidden="true">%(nr)s</span>
            <h3 class="karte__titel"><a href="%(ziel)s">%(titel)s</a></h3>
            <p class="karte__zeile">%(zeile)s</p>
          </li>'''


def karte(nr, ton, titel, ziel, zeile):
    return KARTE % dict(nr=nr, ton=ton, titel=titel, ziel=ziel, zeile=zeile)


ABSCHNITT = '''<section class="abschnitt abschnitt--tint" id="expertise" aria-labelledby="t-expertise">
    <div class="bahn">
      <!-- Links bleibt stehen, rechts laeuft durch - dieselbe Leiste wie
           beim Ablauf. Unter 60 rem Breite stehen beide Spalten einfach
           untereinander. Nichts hier klappt auf oder zu: Die alte Fassung
           tat das und liess beim Scrollen den Boden wandern. -->
      <div class="leiste">
        <div class="leiste__fest">
          <div class="kopfzeile">
            <span class="augenbraue">Expertise</span>
            <h2 id="t-expertise">Was wir f&uuml;r Sie machen</h2>
            <p>%(einstieg)s</p>
          </div>

          <div class="sonder">
            <p class="sonder__marke">%(marke)s <span aria-hidden="true">&middot;</span> %(zusatz)s</p>
            <h3 class="sonder__titel">%(titel)s</h3>
            <p class="sonder__text">%(text)s</p>
            <a class="knopf knopf--voll" href="%(ziel)s">%(wort)s <span aria-hidden="true">&rarr;</span></a>
          </div>
        </div>

        <ol class="karten">
%(karten)s
        </ol>
      </div>
    </div>
  </section>'''


p = 'index.html'
s = io.open(p, encoding='utf-8').read()

neu = ABSCHNITT % dict(einstieg=EINSTIEG,
                       karten='\n'.join(karte(*k) for k in KARTEN),
                       **SONDER)
alt = re.search(r'<section class="abschnitt[^"]*" id="expertise".*?\n  </section>',
                s, re.S).group(0)
s = s.replace(alt, neu)

s = re.sub(r'<footer>.*?</footer>', lambda m: fuss(''), s, count=1, flags=re.S)
io.open(p, 'w', encoding='utf-8').write(s)
print('Startseite: %d Karten in der Leistungsleiste' % len(KARTEN))
