# -*- coding: utf-8 -*-
import io, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bauen import fuss

# (Ordner, Titel, Pille, Icon, Text)
KACHELN = [
 ('check/', 'Kurzcheck', 'kostenlos', ' leistung--mint',
  '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.2 15.2 21 21"/>',
  'Acht Kernpunkte an Ihrer Startseite, in Sekunden, ohne Anmeldung. Ampel, Fehler im Klartext, PDF zum Mitnehmen.'),
 ('webdesign/#barrierefreiheit', 'Barrierefreiheit', '45 + 6', '',
  '<path d="M4 5h16v12H4z"/><path d="M8 21h8M12 17v4"/><path d="M8 9h8M8 12.5h5"/>',
  'Kontraste, Tastatur, Screenreader, Formulare, Handy. Jeder Befund mit Priorit&auml;t, Screenshot und Vorschlag.'),
 ('webdesign/#umsetzung', 'Umsetzung', 'bis 15 Seiten', '',
  '<path d="M4 20h4l10-10a2.8 2.8 0 0 0-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
  'Wir beheben die Befunde selbst, direkt in Ihrem System &ndash; WordPress eingeschlossen &ndash; und pr&uuml;fen am Ende nach.'),
 ('webdesign/', 'Webdesign', 'neu gebaut', '',
  '<path d="M3 5h18v14H3z"/><path d="M3 9h18M8 9v10"/>',
  'Entwurf und Aufbau als ein St&uuml;ck, zug&auml;nglich von der ersten Zeile an. Mit Ihren Farben, nicht mit unserer Vorlage.'),
 ('cms/', 'Content-Management-System', 'zwei Wege', '',
  '<path d="m12 4 8 4-8 4-8-4z"/><path d="m4 12 8 4 8-4M4 16l8 4 8-4"/>',
  'Der Bereich, in dem Sie selbst pflegen &ndash; WordPress oder einer, den wir f&uuml;r Sie programmieren.'),
 ('seo/', 'SEO', 'Technik + Inhalt', '',
  '<path d="M4 19h16"/><path d="m6 15 4-4 3 3 5-6"/><path d="M18 8h-3M18 8v3"/>',
  'Titel, &Uuml;berschriften, Seitenstruktur, Ladezeit, Search Console. Damit Google versteht, worum es geht.'),
 ('social-media/', 'Social Media', 'fester Rhythmus', '',
  '<path d="M4 5h16v11H8l-4 4z"/><path d="M8 9h8M8 12.5h5"/>',
  'Beitr&auml;ge nach Redaktionsplan, mit Alternativtext und Untertiteln. Dieselbe Sorgfalt wie auf Ihrer Website.'),
 ('ki-automatisierung/', 'KI &amp; Automatisierung', 'neu', ' leistung--mint',
  '<rect x="5" y="7" width="14" height="11" rx="2.5"/><path d="M12 3v4M9 12h.01M15 12h.01M9.5 15.5h5"/>',
  'Pr&uuml;fungen, die bei jeder &Auml;nderung mitlaufen. Alternativtexte, die das Feld vorschl&auml;gt. Entworfen von der Maschine, freigegeben von Hand.'),
]

def kachel(ziel, titel, pille, extra, pfad, text):
    return '''        <article class="leistung%s">
          <div class="leistung__kopf">
            <span class="leistung__icon" aria-hidden="true"><svg viewBox="0 0 24 24">%s</svg></span>
            <span class="leistung__zahl">%s</span>
          </div>
          <h3><a href="%s">%s</a></h3>
          <p>%s</p>
        </article>''' % (extra, pfad, pille, ziel, titel, text)

p='index.html'; s=io.open(p,encoding='utf-8').read()

neu_raster = '      <div class="expertise">\n' + \
             '\n'.join(kachel(*k) for k in KACHELN) + '\n      </div>'
alt_raster = re.search(r'      <div class="expertise">.*?\n      </div>', s, re.S).group(0)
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

# Hero-Knopf und Kurzcheck-Abschnitt zeigen weiter richtig; Kontakttafel bleibt.
io.open(p,'w',encoding='utf-8').write(s)
print('Startseite: %d Kacheln' % len(KACHELN))
