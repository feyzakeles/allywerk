# -*- coding: utf-8 -*-
import io, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bauen import seite, kopf, kopf_ersetzen, schluss, fuss, muster_nav, entity_frei, OBEN
from nav import block
from dienste import DIENSTE, KURZCHECK, EXTRA_KARTEN

# Karten der Übersicht: die vier zu /webdesign/ gehörenden zuerst, dann
# die Leistungen mit eigener Seite.
ALLE = list(EXTRA_KARTEN) + [(o + '/', g, t, k, p) for o, g, t, k, p, _, _, _ in DIENSTE]

GRUPPEN = ['Webdesign', 'Web &amp; App', 'Marketing', 'KI']
BESCHREIBUNG = {
 'Webdesign': 'Alles, was wir an einer Website selbst machen: neu bauen, pr&uuml;fen, in Ordnung bringen &ndash; und der kostenlose Kurzcheck als erster Blick.',
 'Web &amp; App': 'Der Bereich, in dem Sie danach selbst arbeiten &ndash; und das, worauf Ihre Website l&auml;uft.',
 'Marketing': 'Damit die fertige Seite auch gefunden wird und etwas darauf steht, das jemand liest.',
 'KI': 'Wiederkehrende Arbeit an kleine Programme abgeben, mit einem Menschen, der freigibt.',
}

def karte(ziel, titel, kurz, pille):
    return '''        <article class="leistung">
          <span class="leistung__zahl leistung__zahl--allein">%s</span>
          <h3><a href="../%s">%s</a></h3>
          <p>%s</p>
        </article>''' % (pille, ziel, titel, kurz)

teile = []
for i, g in enumerate(GRUPPEN):
    karten = '\n'.join(karte(z, t, k, p) for z, gr, t, k, p in ALLE if gr == g)
    teile.append('''  <section class="abschnitt%(tint)s" id="%(id)s" aria-labelledby="t-%(id)s">
    <div class="bahn">
      <div class="kopfzeile kopfzeile--breit">
        <div>
          <span class="augenbraue">Gruppe</span>
          <h2 id="t-%(id)s">%(g)s</h2>
        </div>
        <p>%(b)s</p>
      </div>
      <div class="expertise">
%(k)s
      </div>
    </div>
  </section>''' % dict(tint=' abschnitt--tint' if i % 2 else '',
                       id=['webdesign','web','marketing','ki'][i], g=g,
                       b=BESCHREIBUNG[g], k=karten))

INHALT = '''  <section class="abschnitt" aria-labelledby="t-oben">
    <div class="bahn">
      <div class="kopfzeile kopfzeile--breit">
        <div>
          <span class="augenbraue">Leistungen</span>
          <h1 id="t-oben">Elf Leistungen, alles aus einer Hand</h1>
        </div>
        <p>Pr&uuml;fen, bauen, sichtbar werden &ndash; und alles davon selbst gemacht, nicht weitergereicht. Was eine Pr&uuml;fung oder eine Website kostet, sagen wir im Angebot: fester Preis, fester Umfang, feste Seitenzahl.</p>
      </div>
    </div>
  </section>

''' + '\n\n'.join(teile)

seite('leistungen', 'Leistungen – Allywerk, Köln',
      'Barrierefreiheit, Umsetzung, Webdesign, Content-Management-System, UX/UI, Hosting, SEO, Social Media, Texte und KI. Elf Leistungen aus einer Hand. Köln.',
      INHALT)
print('gebaut: /leistungen/ mit %d Karten' % len(ALLE))

def nachruesten(s):
    """Sprungmarke und Nach-oben-Knopf in einer fertigen Seite ergänzen,
       falls sie fehlen. Die vom Generator gebauten Seiten bringen beides
       schon mit; index.html, /check/, /ueber/, /kontakt/ und die beiden
       Rechtsseiten werden nicht neu gebaut, sondern nur nachgezogen."""
    if 'id="seitenanfang"' not in s:
        s = s.replace('<header class="kopf">',
                      '<div id="seitenanfang" tabindex="-1"></div>\n\n<header class="kopf">', 1)
    if 'class="nach-oben"' not in s:
        s = s.replace('\n</main>', '\n\n' + OBEN + '\n\n</main>', 1)
    return s


# ---------------- /ueber/ und /kontakt/: Kopf neu, Schlussblock anhängen ----
for ordner in ['ueber', 'kontakt']:
    p = ordner + '/index.html'
    s = io.open(p, encoding='utf-8').read()
    s = kopf_ersetzen(s, '../')
    s = nachruesten(s)
    s = re.sub(r'<footer>.*?</footer>', lambda m: fuss('../'), s, count=1, flags=re.S)
    if ordner != 'kontakt' and 't-schluss' not in s:
        s = s.replace('\n</main>', '\n\n' + schluss('../') + '\n\n</main>')
    io.open(p, 'w', encoding='utf-8').write(s)
    print('aktualisiert: /%s/' % ordner)

# ---------------- übrige Seiten: Kopf neu, Schlussblock anhängen -----------
UEBRIGE = {'index.html': '', 'check/index.html': '../',
           'impressum.html': './', 'datenschutz.html': './'}
# Keine Kontakttafel bekommen: die Startseite (hat ihre eigene, mit der
# Mailto-Adresse), /kontakt/ (wäre ein Verweis auf sich selbst) und die
# beiden Rechtsseiten – dort ist ein Verkaufsaufruf fehl am Platz.
OHNE_TAFEL = {'index.html', 'impressum.html', 'datenschutz.html'}
for datei, pre in UEBRIGE.items():
    s = io.open(datei, encoding='utf-8').read()
    s = kopf_ersetzen(s, pre)
    s = nachruesten(s)
    if datei not in OHNE_TAFEL and 't-schluss' not in s:
        s = s.replace('\n</main>', '\n\n' + schluss(pre) + '\n\n</main>')
    io.open(datei, 'w', encoding='utf-8').write(s)
    print('aktualisiert: %s' % datei)
