# -*- coding: utf-8 -*-
import io, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bauen import kopf_ersetzen, fuss, OBEN

# Die Übersichtsseite /leistungen/ gibt es seit dem 18.12.2026 nicht
# mehr; ihre Aufgabe übernimmt die Leistungsliste auf der Startseite.
# Unter /leistungen/ steht nur noch eine Weiterleitung, von Hand
# gepflegt. Alles, was früher hier stand, baute diese eine Seite.


MUSTER_TAFEL = re.compile(r'\n*  <section class="schluss".*?\n  </section>\n*', re.S)


def ohne_tafel(s):
    """Die Kontakttafel herausnehmen, falls sie noch dasteht.

       Sie ist am 22.12.2026 auf Feyzas Wunsch weggefallen. Die zehn
       Leistungsseiten werden ohnehin neu gebaut; index.html, /ueber/,
       /kontakt/ und die beiden Rechtsseiten nicht - dort muss sie
       herausgeschnitten werden. Laeuft ins Leere, sobald sie weg ist,
       und kann deshalb bei jedem Lauf mitlaufen."""
    return MUSTER_TAFEL.sub('\n\n', s, count=1)


def nachruesten(s):
    """Sprungmarke und Nach-oben-Knopf in einer fertigen Seite ergänzen,
       falls sie fehlen. Die vom Generator gebauten Seiten bringen beides
       schon mit; index.html, /ueber/, /kontakt/ und die beiden
       Rechtsseiten werden nicht neu gebaut, sondern nur nachgezogen."""
    if 'id="seitenanfang"' not in s:
        s = s.replace('<header class="kopf">',
                      '<div id="seitenanfang" tabindex="-1"></div>\n\n<header class="kopf">', 1)
    # Der schwebende Knopf wird immer ersetzt, nicht nur ergaenzt.
    # Am 22.12.2026 steckte dort kurz auch LinkedIn; die fuenf nicht
    # neu gebauten Seiten (index, /ueber/, /kontakt/ und die beiden
    # Rechtsseiten) behielten ihn deshalb, waehrend die zehn erzeugten
    # schon den neuen hatten. Ein Ergaenzen-wenn-fehlt faellt genau
    # dann auf die Nase, wenn sich der Block aendert.
    alt = re.search(r'  <div class="(?:schwebe|nach-oben)">.*?\n  </div>', s, re.S)
    if alt:
        s = s.replace(alt.group(0), OBEN, 1)
    else:
        s = s.replace('\n</main>', '\n\n' + OBEN + '\n\n</main>', 1)
    return s


# ---------------- /ueber/ und /kontakt/: Kopf neu, Schlussblock anhängen ----
for ordner in ['ueber', 'kontakt']:
    p = ordner + '/index.html'
    s = io.open(p, encoding='utf-8').read()
    s = kopf_ersetzen(s, '../')
    s = nachruesten(s)
    s = ohne_tafel(s)
    s = re.sub(r'<footer[^>]*>.*?</footer>', lambda m: fuss('../'), s, count=1, flags=re.S)
    io.open(p, 'w', encoding='utf-8').write(s)
    print('aktualisiert: /%s/' % ordner)

# ---------------- übrige Seiten: Kopf neu, Schlussblock anhängen -----------
# /check/ steht nicht mehr darin: Dort liegt seit dem 18.12.2026 nur
# noch eine Weiterleitung auf /barrierefreiheit/#kurzcheck, von Hand
# gepflegt und ohne Kopf, Fuss und Schlussblock.
UEBRIGE = {'index.html': '',
           'impressum.html': './', 'datenschutz.html': './'}
for datei, pre in UEBRIGE.items():
    s = io.open(datei, encoding='utf-8').read()
    s = kopf_ersetzen(s, pre)
    s = nachruesten(s)
    s = ohne_tafel(s)
    # Auch der Fuss, nicht nur der Kopf. Bis zum 22.12.2026 stand hier
    # nur kopf_ersetzen - Impressum und Datenschutz trugen deshalb noch
    # den alten Fuss, waehrend ihn alle anderen Seiten schon neu hatten.
    s = re.sub(r'<footer[^>]*>.*?</footer>', lambda m: fuss(pre), s, count=1, flags=re.S)
    io.open(datei, 'w', encoding='utf-8').write(s)
    print('aktualisiert: %s' % datei)
