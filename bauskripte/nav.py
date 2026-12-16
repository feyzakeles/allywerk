# -*- coding: utf-8 -*-
"""Baut den Navigationsblock. Alle Adressen entstehen aus einem einzigen
   Präfix zur Wurzel ('' auf der Startseite, '../' in einem Ordner,
   './' bei Impressum und Datenschutz). Ein Verweis auf die eigene Seite
   ist dabei unschädlich – er landet wieder dort, wo man steht."""

IC_UEBER = '<circle cx="12" cy="8" r="3.4"/><path d="M4.5 20a7.5 7.5 0 0 1 15 0"/>'
IC_LEIST = '<path d="M4 5h7v7H4zM13 5h7v7h-7zM4 14h7v5H4zM13 14h7v5h-7z"/>'
IC_KONT  = '<path d="M3.5 6h17v12h-17z"/><path d="m3.5 7 8.5 6 8.5-6"/>'

# (Ziel relativ zur Wurzel, Name im Menü, Zusatz). Barrierefreiheit und
# Umsetzung sind Abschnitte von /webdesign/, keine eigenen Seiten.
SPALTEN = [
    ('web', 'Web &amp; App', [
        ('webdesign/',                  'Webdesign',                 ''),
        ('check/',                      'Kurzcheck',                 'kostenlos'),
        ('webdesign/#barrierefreiheit', 'Barrierefreiheit',          ''),
        ('webdesign/#umsetzung',        'Umsetzung',                 ''),
        ('cms/',                        'Content-Management-System', ''),
        ('ux-ui/',                      'UX / UI',                   ''),
        ('hosting/',                    'Hosting &amp; Domain',      ''),
    ]),
    ('marketing', 'Marketing', [
        ('seo/',              'SEO',              ''),
        ('social-media/',     'Social Media',     ''),
        ('texte-und-bilder/', 'Texte und Bilder', ''),
    ]),
    ('ki', 'KI', [
        ('ki-automatisierung/', 'KI &amp; Automatisierung', 'neu'),
    ]),
]

def ikon(pfad):
    return ('<span class="schublade__icon" aria-hidden="true">'
            '<svg viewBox="0 0 24 24">' + pfad + '</svg></span>')

def block(pre):
    z = []
    for schluessel, titel, punkte in SPALTEN:
        z.append('            <div>')
        z.append('              <p class="nav-panel__titel" id="np-%s">%s</p>' % (schluessel, titel))
        z.append('              <ul aria-labelledby="np-%s">' % schluessel)
        for ziel, name, zusatz in punkte:
            extra = ' <span>%s</span>' % zusatz if zusatz else ''
            z.append('                <li><a href="%s%s">%s%s</a></li>' % (pre, ziel, name, extra))
        z.append('              </ul>')
        z.append('            </div>')
    spalten = '\n'.join(z)

    return '''      <div class="schublade__rollen">
        <ul class="nav-haupt">
          <li><a href="%(pre)sueber/">%(ic_u)s&Uuml;ber mich</a></li>
          <li class="nav-aus">
            <span class="nav-aus__zeile">
              <a href="%(pre)sleistungen/">%(ic_l)sLeistungen</a>
              <button class="nav-aus__knopf" type="button" aria-expanded="false" aria-controls="nav-leistungen" hidden>
                <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>
                <span class="nur-sr">Leistungen aufklappen</span>
              </button>
            </span>
            <div class="nav-panel" id="nav-leistungen" hidden>
              <div class="nav-panel__bahn">
%(spalten)s
              </div>
              <div class="nav-panel__fuss">
                <a class="nav-panel__alle" href="%(pre)sleistungen/">Alle Leistungen <span aria-hidden="true">&rarr;</span></a>
              </div>
            </div>
          </li>
          <li><a href="%(pre)skontakt/">%(ic_k)sKontakt</a></li>
        </ul>
      </div>''' % dict(pre=pre, spalten=spalten,
                       ic_u=ikon(IC_UEBER), ic_l=ikon(IC_LEIST), ic_k=ikon(IC_KONT))
