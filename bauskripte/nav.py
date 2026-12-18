# -*- coding: utf-8 -*-
"""Baut das Menü im Kopf. Alle Adressen entstehen aus einem einzigen
   Präfix zur Wurzel ('' auf der Startseite, '../' in einem Ordner,
   './' bei Impressum und Datenschutz). Ein Verweis auf die eigene Seite
   ist dabei unschädlich – er landet wieder dort, wo man steht.

   Das Menü steht im HTML als ganz gewöhnliche Liste im Kopf. Erst das
   Skript macht daraus die Vollbildfläche und blendet sie aus. Ohne
   JavaScript bleibt es eine sichtbare Liste – lang, aber vollständig
   bedienbar. Deshalb trägt jeder Punkt seinen Untertitel im Text und
   nicht in einem title-Attribut."""

IC = {
 'webdesign': '<path d="M3 5h18v14H3z"/><path d="M3 9h18M8 9v10"/>',
 'barriere':  '<path d="M4 5h16v12H4z"/><path d="M8 21h8M12 17v4"/><path d="M8 9h8M8 12.5h5"/>',
 'app':       '<rect x="7" y="3" width="10" height="18" rx="2.4"/><path d="M10.5 6.2h3M11 18h2"/>',
 'social':    '<path d="M4 5h16v11H8l-4 4z"/><path d="M8 9h8M8 12.5h5"/>',
 'ki':        '<rect x="5" y="7" width="14" height="11" rx="2.5"/><path d="M12 3v4M9 12h.01M15 12h.01M9.5 15.5h5"/>',
 'ueber':     '<circle cx="12" cy="8" r="3.4"/><path d="M4.5 20a7.5 7.5 0 0 1 15 0"/>',
 'kontakt':   '<path d="M3.5 6h17v12h-17z"/><path d="m3.5 7 8.5 6 8.5-6"/>',
}

# Eine Spalte, fünf Leistungen, darunter das Unternehmen. Das Menü ist
# seit dem 18.12.2026 kein Verzeichnis der Website mehr, sondern eine
# Auswahl: Wer es öffnet, soll in einem Blick entscheiden können, nicht
# lesen müssen.
#
# Nicht mehr im Menü, mit Absicht:
#   CMS, UX/UI, SEO, Hosting – stehen als Abschnitt „Dazu gehört“ auf
#     /webdesign/ und einzeln in der Leistungsliste auf der Startseite.
#   Kurzcheck, Umsetzung      – Abschnitte von /barrierefreiheit/.
#   Texte und Bilder          – nur noch Leistungsliste und Sitemap.
# Alle Seiten bleiben erreichbar und stehen weiter in der sitemap.xml;
# was hier fehlt, fehlt im Menü, nicht auf der Website.
#
# (Ziel relativ zur Wurzel, Name, Untertitel, Symbol)
LEISTUNGEN = [
 ('webdesign/',          'Webdesign',               'Neu gebaut, zug&auml;nglich von der ersten Zeile an', 'webdesign'),
 ('barrierefreiheit/',   'Barrierefreiheit',        'Pr&uuml;fen, beheben, nachpr&uuml;fen',               'barriere'),
 ('app/',                'App-Entwicklung',         'Wenn eine Website nicht reicht',                      'app'),
 ('ki-automatisierung/', 'KI &amp; Automatisierung','Pr&uuml;fungen, die mitlaufen',                       'ki'),
 ('social-media/',       'Social Media',            'Mit Alternativtext und Untertiteln',                  'social'),
]

# Die zweite Zeile: zwei Wörter nebeneinander, ohne Symbol und ohne
# Untertitel. Sie sollen nicht wie eine sechste Leistung aussehen.
FIRMA = [
 ('ueber/',   '&Uuml;ber uns'),
 ('kontakt/', 'Kontakt'),
]

def liste(pre):
    z = ['          <p class="menue__titel" id="m-leistungen">Leistungen</p>',
         '          <ul class="menue__punkte" aria-labelledby="m-leistungen">']
    for ziel, name, unter, sym in LEISTUNGEN:
        z.append('            <li><a href="%s%s">' % (pre, ziel))
        z.append('              <span class="menue__icon" aria-hidden="true">'
                 '<svg viewBox="0 0 24 24">%s</svg></span>' % IC[sym])
        z.append('              <span class="menue__wort"><strong>%s</strong>'
                 '<span>%s</span></span>' % (name, unter))
        z.append('            </a></li>')
    z.append('          </ul>')
    z.append('          <ul class="menue__firma" aria-label="Unternehmen">')
    for ziel, name in FIRMA:
        z.append('            <li><a href="%s%s">%s</a></li>' % (pre, ziel, name))
    z.append('          </ul>')
    return '\n'.join(z)


def block(pre):
    """Der Menuekasten. Aussen ein <div>, innen das <nav>: Das Skript
       macht aus dem <div> beim Start einen Dialog (role, aria-modal) und
       blendet ihn aus. Haengte man beides ans <nav>, waere der
       Navigationsbereich als Landmarke verschwunden - und ohne
       JavaScript stuende dort ein Dialog, den niemand schliessen kann."""
    return '''  <div class="menue" id="menue">
    <div class="menue__bahn">
      <button class="menue__zu" type="button" hidden>
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18"/></svg>
        <span class="nur-sr">Men&uuml; schlie&szlig;en</span>
      </button>
      <nav class="menue__nav" aria-label="Hauptmen&uuml;">
        <div class="menue__saeule">
%(liste)s
        </div>
      </nav>
      <div class="menue__fuss">
        <a class="knopf knopf--voll" href="%(pre)skontakt/">Projekt anfragen <span aria-hidden="true">&rarr;</span></a>
        <p class="menue__recht">
          <a href="%(pre)simpressum.html">Impressum</a>
          <a href="%(pre)sdatenschutz.html">Datenschutz</a>
        </p>
      </div>
    </div>
  </div>''' % dict(pre=pre, liste=liste(pre))
