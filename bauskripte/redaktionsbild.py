# -*- coding: utf-8 -*-
"""Macht aus Feyzas Dashboard-Entwurf eine Seite in Allywerks Farben.

   Der Entwurf kam aus einem anderen Satz: Inter, Orange, Blau, blaue
   Graustufen. Hier wird er nicht Farbe fuer Farbe umgeschrieben -
   das waeren ueber sechzig Stellen -, sondern nach Farbton
   umgerechnet:

       Orange (15-50 Grad)   ->  Violett
       Blau   (200-245)      ->  Violett-Mitte
       Gruen  (140-185)      ->  Teal, der Ton der Seite
       Neutral (wenig Saettigung) -> violett getoent, wie --rahmen
       Rot    bleibt Rot, es ist eine Warnfarbe

   Helligkeit und Saettigung bleiben stehen. Dadurch behaelt der
   Entwurf seine Abstufungen, auch die, die nur um ein paar Prozent
   auseinanderliegen.

   Aufruf aus dem Wurzelverzeichnis:

       python3 bauskripte/redaktionsbild.py

   Ergebnis ist bauskripte/redaktion-dashboard.html. Daraus entsteht
   das Bild auf der Seite, und zwar so:

     Fenster 1240 x H, doppelte Aufloesung. 1240, weil der Entwurf
     unter 1100 px umbricht und weil alles darin bei schmalerem
     Fenster groesser wird - das Bild steht auf der Seite ohnehin nur
     rund 1376 px breit. H ist die Unterkante der letzten Tafel, die
     noch ganz ins Fenster passt, plus 23 px Luft; am 24.12.2026 waren
     das 1026.

     Vor der Aufnahme bekommen die Balken des Diagramms
     visibility:hidden - nur verstecken, nicht entfernen, damit nichts
     verrutscht. Sie liegen auf der Seite als echte Elemente ueber dem
     Bild und wachsen beim Scrollen; im Bild waeren sie starr.

     Ihre Masse werden vorher gemessen (#bars .bar, Rechtecke relativ
     zur Aufnahme) und als Prozentwerte nach bauskripte/balken.json
     geschrieben. bauen.py liest die Datei und setzt daraus die Lage
     im Markup.
"""
import colorsys, io, re, sys

QUELLE = '/Users/FeyzaKeles/Downloads/redaktionsbereich-dashboard (1).html'
ZIEL = 'bauskripte/redaktion-dashboard.html'

VIOLETT = 272 / 360.0
MITTE = 262 / 360.0
TEAL = 168 / 360.0
NEUTRAL = 264 / 360.0


def dreh(treffer):
    s = treffer.group(0)
    roh = s[1:]
    rest = ''
    if len(roh) == 3:
        roh = ''.join(c * 2 for c in roh)
    elif len(roh) == 8:            # mit Deckkraft hinten dran
        rest, roh = roh[6:], roh[:6]
    elif len(roh) != 6:
        return s
    r, g, b = (int(roh[i:i+2], 16) / 255.0 for i in (0, 2, 4))
    h, l, sat = colorsys.rgb_to_hls(r, g, b)
    grad = h * 360
    if sat < 0.12:                                  # grau
        h, sat = NEUTRAL, min(0.30, max(sat * 2.4, 0.12 if l < 0.97 else 0.22))
    elif 15 <= grad <= 50:
        # Nur den Ton zu drehen reicht nicht: Das Orange des Entwurfs ist
        # zu 89 % gesaettigt, Allywerks Violett zu 29. Ungebremst kaeme
        # ein grelles Magenta heraus. Die Deckelung laesst helle
        # Toenungen in Ruhe und nimmt nur den kraeftigen Farben die
        # Lautstaerke.
        h, sat = VIOLETT, min(sat, 0.42)
    elif 200 <= grad <= 245:
        h, sat = MITTE, min(sat, 0.42)
    elif 140 <= grad <= 185:
        h = TEAL                       # Teal ist auch im Satz kraeftig
    r, g, b = colorsys.hls_to_rgb(h, l, sat)
    return '#%02x%02x%02x%s' % (round(r*255), round(g*255), round(b*255), rest)


SCHRIFT = '''
<style>
/* Dieselben Schriften wie auf der Seite, aus demselben Ordner. */
@font-face{font-family:'Atkinson Hyperlegible';font-style:normal;font-weight:400;
  src:url('../fonts/atkinson-400-latin.woff2') format('woff2')}
@font-face{font-family:'Atkinson Hyperlegible';font-style:normal;font-weight:700;
  src:url('../fonts/atkinson-700-latin.woff2') format('woff2')}
@font-face{font-family:'IBM Plex Mono';font-style:normal;font-weight:500;
  src:url('../fonts/plexmono-500-latin.woff2') format('woff2')}
body,button,input{font-family:'Atkinson Hyperlegible',ui-sans-serif,system-ui,sans-serif!important}
.nav-label{font-family:'IBM Plex Mono',ui-monospace,monospace!important;letter-spacing:.09em!important}
</style>
</head>'''

s = io.open(QUELLE, encoding='utf-8').read()
s = re.sub(r'#[0-9a-fA-F]{3,8}\b', dreh, s)
s = s.replace('Inter,', '')
s = s.replace('</head>', SCHRIFT, 1)
io.open(ZIEL, 'w', encoding='utf-8').write(s)
print('geschrieben: %s (%d Zeichen)' % (ZIEL, len(s)))
