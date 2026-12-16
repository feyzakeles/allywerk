# -*- coding: utf-8 -*-
# Baut die Kachelwand auf der Startseite: acht Leistungen als Raster,
# links die Markenkachel. Das Bild jeder Kachel ist gerechnet (Verlauf
# plus Linienmuster), die Farben stehen in stil.css bei .kachel--*.
import io, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bauen import fuss

# (Ziel, Titel, Pille, Klassenendung, Zeile)
KACHELN = [
 ('check/', 'Kurzcheck', 'kostenlos', 'check',
  'Acht Kernpunkte, in Sekunden, ohne Anmeldung.'),
 ('webdesign/#barrierefreiheit', 'Barrierefreiheit', '45 + 6 Pr&uuml;fungen', 'pruefen',
  'Kontraste, Tastatur, Screenreader, Formulare, Handy.'),
 ('webdesign/#umsetzung', 'Umsetzung', 'bis 15 Seiten', 'umsetzung',
  'Wir beheben die Befunde selbst und pr&uuml;fen nach.'),
 ('webdesign/', 'Webdesign', 'neu gebaut', 'webdesign',
  'Entwurf und Aufbau als ein St&uuml;ck, mit Ihren Farben.'),
 ('cms/', 'Content-Management-System', 'zwei Wege', 'cms',
  'WordPress oder einer, den wir f&uuml;r Sie programmieren.'),
 ('seo/', 'SEO', 'Technik + Inhalt', 'seo',
  'Damit Google versteht, worum es auf Ihrer Seite geht.'),
 ('social-media/', 'Social Media', 'fester Rhythmus', 'social',
  'Beitr&auml;ge mit Alternativtext und Untertiteln.'),
 ('ki-automatisierung/', 'KI &amp; Automatisierung', 'neu', 'ki',
  'Pr&uuml;fungen, die bei jeder &Auml;nderung mitlaufen.'),
]

MARKE = ('Barrierefreie Websites aus K&ouml;ln. F&uuml;r kleine Unternehmen, Praxen und '
         'Vereine, die gefunden werden wollen &ndash; und f&uuml;r alle benutzbar sein m&uuml;ssen.')

def kachel(ziel, titel, pille, klasse, zeile):
    return '''        <article class="kachel kachel--%s">
          <span class="kachel__bild" aria-hidden="true"></span>
          <span class="kachel__marke">%s</span>
          <h3 class="kachel__titel"><a href="%s">%s</a></h3>
          <p class="kachel__zeile">%s</p>
        </article>''' % (klasse, pille, ziel, titel, zeile)

marke = '''        <div class="kachelwand__marke">
          <img class="kachelwand__logo" src="img/logo.svg" alt="" width="136" height="24">
          <p>%s</p>
        </div>''' % MARKE

p='index.html'; s=io.open(p,encoding='utf-8').read()

neu_raster = ('      <div class="kachelwand">\n\n' + marke + '\n\n' +
              '\n\n'.join(kachel(*k) for k in KACHELN) + '\n\n      </div>')
alt_raster = re.search(r'      <div class="kachelwand">.*?\n      </div>', s, re.S).group(0)
s = s.replace(alt_raster, neu_raster)

# Einleitung über dem Raster
alt_ein = re.search(r'<p>(Ich|Wir) pr&uuml;f[et].{0,400}?</p>', s, re.S).group(0)
neu_ein = ('<p>Wir pr&uuml;fen, bauen und betreuen &ndash; vom kostenlosen Kurzcheck &uuml;ber Barrierefreiheit '
           'und Webdesign bis zu SEO, Social Media und Automatisierung. Alles aus einer Hand, von Leuten, die den Code '
           'selbst schreiben. Was Sie bei uns nicht bekommen: Branding-Workshops, Google-Anzeigen und '
           'Overlay-Kn&ouml;pfe, die Barrierefreiheit nur behaupten.</p>')
s = s.replace(alt_ein, neu_ein)

# Fußzeile vereinheitlichen
s = re.sub(r'<footer>.*?</footer>', lambda m: fuss(''), s, count=1, flags=re.S)

io.open(p,'w',encoding='utf-8').write(s)
print('Startseite: %d Kacheln in der Wand' % len(KACHELN))
