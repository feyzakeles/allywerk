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
 'check':     '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.2 15.2 21 21"/>',
 'barriere':  '<path d="M4 5h16v12H4z"/><path d="M8 21h8M12 17v4"/><path d="M8 9h8M8 12.5h5"/>',
 'umsetzung': '<path d="M4 20h4l10-10a2.8 2.8 0 0 0-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
 'app':       '<rect x="7" y="3" width="10" height="18" rx="2.4"/><path d="M10.5 6.2h3M11 18h2"/>',
 'cms':       '<path d="m12 4 8 4-8 4-8-4z"/><path d="m4 12 8 4 8-4M4 16l8 4 8-4"/>',
 'uxui':      '<path d="M4 5h16v14H4z"/><path d="M4 10h16"/><circle cx="7" cy="7.5" r=".9"/>',
 'hosting':   '<rect x="3.5" y="5" width="17" height="5.5" rx="1.6"/><rect x="3.5" y="13.5" width="17" height="5.5" rx="1.6"/><path d="M7 7.75h.01M7 16.25h.01"/>',
 'seo':       '<path d="M4 19h16"/><path d="m6 15 4-4 3 3 5-6"/><path d="M18 8h-3M18 8v3"/>',
 'social':    '<path d="M4 5h16v11H8l-4 4z"/><path d="M8 9h8M8 12.5h5"/>',
 'texte':     '<path d="M5 4h9l5 5v11H5z"/><path d="M14 4v5h5"/><path d="M8.5 13h7M8.5 16.5h4.5"/>',
 'ki':        '<rect x="5" y="7" width="14" height="11" rx="2.5"/><path d="M12 3v4M9 12h.01M15 12h.01M9.5 15.5h5"/>',
 'ueber':     '<circle cx="12" cy="8" r="3.4"/><path d="M4.5 20a7.5 7.5 0 0 1 15 0"/>',
 'kontakt':   '<path d="M3.5 6h17v12h-17z"/><path d="m3.5 7 8.5 6 8.5-6"/>',
}

# (Schlüssel, Überschrift, [(Ziel relativ zur Wurzel, Name, Untertitel,
#  Symbol, Zusatz)]). Barrierefreiheit und Umsetzung sind Abschnitte von
# /webdesign/, keine eigenen Seiten – sie stehen deshalb direkt unter
# Webdesign, zusammen mit dem Kurzcheck, der auf dasselbe zielt.
SPALTEN = [
 ('webdesign', 'Webdesign', [
  ('webdesign/',                  'Webdesign',                 'Neu gebaut, zug&auml;nglich von der ersten Zeile an', 'webdesign', ''),
  ('webdesign/#barrierefreiheit', 'Barrierefreiheit',          '45 Pr&uuml;fpunkte nach WCAG 2.2 AA',                'barriere',  ''),
  ('check/',                      'Kurzcheck',                 'Acht Kernpunkte in Sekunden',                        'check',     'kostenlos'),
  ('webdesign/#umsetzung',        'Umsetzung',                 'Befunde beheben und nachpr&uuml;fen',                'umsetzung', ''),
  ('app/',                        'App-Entwicklung',           'Wenn eine Website nicht reicht',                     'app',       'neu'),
  ('cms/',                        'Content-Management-System', 'WordPress oder selbst programmiert',                 'cms',       ''),
  ('ux-ui/',                      'UX / UI',                   'Aufbau, Wege, Bedienbarkeit',                        'uxui',      ''),
  ('hosting/',                    'Hosting &amp; Domain',      'Wo die Seite liegt und wie sie hei&szlig;t',         'hosting',   ''), ]),
 ('marketing', 'Marketing &amp; KI', [
  ('seo/',                 'SEO',                     'Damit Google versteht, worum es geht', 'seo',    ''),
  ('social-media/',        'Social Media',            'Mit Alternativtext und Untertiteln',   'social', ''),
  ('texte-und-bilder/',    'Texte und Bilder',        'Was auf der Seite steht und zu sehen ist', 'texte', ''),
  ('ki-automatisierung/',  'KI &amp; Automatisierung','Pr&uuml;fungen, die mitlaufen',        'ki',     'neu'),
 ]),
 ('firma', 'Unternehmen', [
  ('ueber/',   '&Uuml;ber uns', 'Wer hinter Allywerk steckt', 'ueber',   ''),
  ('kontakt/', 'Kontakt',       'Schreiben Sie uns',          'kontakt', ''),
 ]),
]

def gruppe(pre, schluessel, titel, punkte):
    z = ['            <div class="menue__gruppe">',
         '              <p class="menue__titel" id="m-%s">%s</p>' % (schluessel, titel),
         '              <ul aria-labelledby="m-%s">' % schluessel]
    for ziel, name, unter, sym, zusatz in punkte:
        pille = ' <span class="menue__pille">%s</span>' % zusatz if zusatz else ''
        z.append('                <li><a href="%s%s">' % (pre, ziel))
        z.append('                  <span class="menue__icon" aria-hidden="true">'
                 '<svg viewBox="0 0 24 24">%s</svg></span>' % IC[sym])
        z.append('                  <span class="menue__wort"><strong>%s%s</strong>'
                 '<span>%s</span></span>' % (name, pille, unter))
        z.append('                </a></li>')
    z += ['              </ul>', '            </div>']
    return '\n'.join(z)

def block(pre):
    """Der Menuekasten. Aussen ein <div>, innen das <nav>: Das Skript
       macht aus dem <div> beim Start einen Dialog (role, aria-modal) und
       blendet ihn aus. Haengte man beides ans <nav>, waere der
       Navigationsbereich als Landmarke verschwunden - und ohne
       JavaScript stuende dort ein Dialog, den niemand schliessen kann."""
    links  = gruppe(pre, *SPALTEN[0])
    rechts = '\n'.join(gruppe(pre, *s) for s in SPALTEN[1:])
    return '''  <div class="menue" id="menue">
    <div class="menue__bahn">
      <button class="menue__zu" type="button" hidden>
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18"/></svg>
        <span class="nur-sr">Men&uuml; schlie&szlig;en</span>
      </button>
      <nav class="menue__nav" aria-label="Hauptmen&uuml;">
        <div class="menue__spalten">
          <div class="menue__spalte">
%(links)s
          </div>
          <div class="menue__spalte">
%(rechts)s
          </div>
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
  </div>''' % dict(pre=pre, links=links, rechts=rechts)
