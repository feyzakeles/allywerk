# -*- coding: utf-8 -*-
# Baut die Leistungsliste auf der Startseite: acht nummerierte Zeilen,
# die sich aufklappen. Die Farben der Flaechen stehen in stil.css bei
# .reihe:nth-child(4n+...).
import io, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bauen import fuss

# (Nummer, Titel, Schwerpunkte, Beschreibung, Knopfbeschriftung, Ziel, Sprungmarke)
REIHEN = [
 ('01', 'Webdesign',
  ['Layouts', 'Typografie', 'Responsive'],
  'Klare, moderne Websites mit starker visueller Hierarchie, sauberer Struktur und Fokus auf '
  'Lesbarkeit und Nutzerf&uuml;hrung.',
  'Mehr erfahren', 'webdesign/', 'r-webdesign'),

 ('02', 'Barrierefreiheit',
  ['WCAG 2.2 AA', 'BFSG', 'Tastatur &amp; Screenreader'],
  'Pr&uuml;fung und Umsetzung nach WCAG 2.2 AA und EN 301&nbsp;549 &ndash; automatisiert und von Hand '
  'getestet, mit klaren Ma&szlig;nahmen statt reiner Overlay-Versprechen.',
  'Pr&uuml;fung anfragen', 'webdesign/#barrierefreiheit', 'r-barrierefreiheit'),

 ('03', 'Content-Management-System',
  ['Redaktionsbereich', 'Pflegeleicht', 'Einweisung'],
  'Intuitive Redaktionsbereiche, in denen Texte und Bilder sicher gepflegt werden k&ouml;nnen, '
  'ohne dass Layout, Kontraste oder Struktur verloren gehen.',
  'Details ansehen', 'cms/', 'r-cms'),

 ('04', 'UX / UI',
  ['Nutzerf&uuml;hrung', 'Interfaces', 'Bedienbarkeit'],
  'Durchdachte Benutzeroberfl&auml;chen und klare Abl&auml;ufe, die Besucher schnell ans Ziel f&uuml;hren '
  'und auf Desktop wie Smartphone zuverl&auml;ssig funktionieren.',
  'Kontakt aufnehmen', 'ux-ui/', 'r-ux-ui'),

 ('05', 'Hosting',
  ['Domain', 'SSL', 'Performance'],
  'Saubere Einrichtung und Begleitung von Hosting, Domain, Zertifikaten und stabiler Auslieferung '
  '&ndash; transparent und mit voller Kontrolle auf Ihrer Seite.',
  'Mehr erfahren', 'hosting/', 'r-hosting'),

 ('06', 'SEO',
  ['Suchmaschinen', 'Seitenstruktur', 'Ladezeit'],
  'Technische und strukturelle Grundlagen f&uuml;r bessere Auffindbarkeit: saubere &Uuml;berschriften, '
  'sinnvolle Verlinkung, starke Ladezeiten und nachvollziehbare Auswertung.',
  'Beratung anfragen', 'seo/', 'r-seo'),

 ('07', 'Social Media',
  ['Content', 'Kampagnen', 'Reichweite'],
  'Gezielte Inhalte und Auftritte f&uuml;r soziale Kan&auml;le, die zur Marke passen und Unternehmen '
  'im Alltag sichtbar machen.',
  'Projekt besprechen', 'social-media/', 'r-social'),

 ('08', 'KI &amp; Automatisierung',
  ['Workflows', 'Zeitersparnis', 'Praxis-Tools'],
  'Sinnvolle KI-Unterst&uuml;tzung und automatisierte Abl&auml;ufe dort, wo sie im Arbeitsalltag '
  'wirklich Zeit sparen und Prozesse verl&auml;sslicher machen.',
  # Diese eine zeigt auf den Kontakt, nicht auf die Leistungsseite:
  # Der Knopf verspricht ein Gespraech, also muss er dorthin fuehren,
  # wo man eines bekommt. Die Seite /ki-automatisierung/ steht weiter
  # im Menue und auf /leistungen/.
  'Gespr&auml;ch vereinbaren', 'kontakt/', 'r-ki'),
]


def punkte(liste):
    # Die Trennpunkte sind Zierde. Mit aria-hidden liest der Screenreader
    # "Layouts Typografie Responsive" statt "Layouts Aufzaehlungszeichen".
    trenner = '<span class="reihe__trenner" aria-hidden="true">&bull;</span>'
    return trenner.join(' %s ' % p for p in liste).strip()


def reihe(nr, titel, schwer, text, wort, ziel, marke):
    return '''        <li class="reihe">
          <h3 class="reihe__kopf">
            <span class="reihe__zahl">%(nr)s</span>
            <span class="reihe__mitte">
              <span class="reihe__titel">%(titel)s</span>
              <span class="reihe__punkte">%(schwer)s</span>
            </span>
            <span class="reihe__pfeil" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg></span>
          </h3>
          <div class="reihe__fach" id="%(marke)s">
            <div class="reihe__inhalt">
              <p class="reihe__text">%(text)s</p>
              <a class="reihe__ruf" href="%(ziel)s">%(wort)s <span aria-hidden="true">&rarr;</span></a>
            </div>
          </div>
        </li>''' % dict(nr=nr, titel=titel, schwer=punkte(schwer), text=text,
                        wort=wort, ziel=ziel, marke=marke)


p = 'index.html'
s = io.open(p, encoding='utf-8').read()

neu = ('      <ol class="leistungsliste">\n'
       + '\n'.join(reihe(*r) for r in REIHEN)
       + '\n      </ol>')
alt = re.search(r'      <ol class="leistungsliste">.*?\n      </ol>', s, re.S).group(0)
s = s.replace(alt, neu)

# Einleitung über der Liste
alt_ein = re.search(r'<p>(Ich|Wir) pr&uuml;f[et].{0,400}?</p>', s, re.S).group(0)
neu_ein = ('<p>Wir pr&uuml;fen, bauen und betreuen &ndash; vom kostenlosen Kurzcheck &uuml;ber Barrierefreiheit '
           'und Webdesign bis zu SEO, Social Media und Automatisierung. Alles aus einer Hand, von Leuten, die den Code '
           'selbst schreiben. Was Sie bei uns nicht bekommen: Branding-Workshops, Google-Anzeigen und '
           'Overlay-Kn&ouml;pfe, die Barrierefreiheit nur behaupten.</p>')
s = s.replace(alt_ein, neu_ein)

s = re.sub(r'<footer>.*?</footer>', lambda m: fuss(''), s, count=1, flags=re.S)
io.open(p, 'w', encoding='utf-8').write(s)
print('Startseite: %d Zeilen in der Leistungsliste' % len(REIHEN))
