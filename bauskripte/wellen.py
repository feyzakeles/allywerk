# -*- coding: utf-8 -*-
"""Rechnet die Wellen-Texturen für die fünf Leistungskarten.

    python3 bauskripte/wellen.py        → img/welle-*.svg

Warum selbst gerechnet und nicht das Bild aus der Vorlage: Dasselbe wie
beim Sternenhimmel und beim Bandverlauf. Eine Seidentextur von einer
Stockseite hängt an einer Lizenz, und niemand kann später nachsehen,
welcher. Hier steht jede Kurve in dieser Datei.

Der Zufall hat einen festen Startwert. Dieselben Dateien kommen bei
jedem Lauf heraus - sonst stünde nach jedem Bauen etwas anderes im
Verzeichnis, und man sähe im Diff nie, ob sich etwas Wesentliches
geändert hat.

So entsteht der Seidenfall: Jede Karte bekommt ein gutes Dutzend
Bänder. Ein Band ist die Fläche zwischen zwei Sinuskurven mit leicht
verschiedener Phase, Amplitude und Dicke. Gefüllt wird es mit einem
Verlauf quer zur Laufrichtung, der an der einen Kante hell anfängt und
zur anderen hin durchsichtig wird. Übereinandergelegt ergibt das die
weichen Kanten und die Lichtkämme, ohne einen einzigen Weichzeichner -
ein <filter> müsste der Browser bei jeder Größe neu rastern, ein
Verlauf nicht.

Die Farben kommen aus derselben Tabelle wie die Karten in stil.css. Wer
eine Karte umfärben will, ändert den Eintrag hier und in
.karte--<name>, dann laufen Textur und Grundfarbe wieder zusammen.

Austauschen: Die fünf Dateien heißen img/welle-<name>.svg und hängen in
.karte__grund als erste Lage im background-image. Darunter liegen die
gerechneten Verläufe als Rückfall - fehlt die Datei, sieht die Karte
immer noch richtig aus, nur glatter. Eine eigene Textur kommt also
unter demselben Namen ins Verzeichnis, ohne dass am CSS etwas zu tun
ist; die Maße sind beliebig, background-size steht auf cover.
"""
import math
import random

BREITE, HOEHE = 1200, 420
BAENDER = 17

# (Name, tief, Mitte, Lichtkamm) - dieselbe Reihenfolge wie die Karten
TOENE = [
 ('webdesign', '#1b1428', '#3b2b57', '#8f74c4'),   # Violett-Anthrazit
 ('barriere',  '#07372e', '#0e6150', '#54c7a8'),   # Petrol, mintgrüner Kamm
 ('app',       '#231a36', '#533d79', '#a98bd8'),   # helleres Violett
 ('ki',        '#092e29', '#115c4c', '#3fae92'),   # tiefes Petrol
 ('social',    '#2a2139', '#4f3b73', '#9a7fd0'),   # Violett, kühler Kamm
]


def kurve(r, y0, amp, phase, welle):
    """Stützpunkte einer Sinuskurve über die ganze Breite. Zwei
       überlagerte Wellenlängen, damit die Linie nicht nach Schulbuch
       aussieht, sondern nach Stoff."""
    punkte = []
    schritte = 12
    for i in range(schritte + 1):
        x = BREITE * i / schritte
        y = (y0
             + math.sin(x / welle + phase) * amp
             + math.sin(x / (welle * 0.43) + phase * 1.7) * amp * 0.28)
        punkte.append((x, y))
    return punkte


def glatt(punkte, rueckwaerts=False):
    """Punkte zu einem weichen Pfad verbinden. Die Kontrollpunkte sitzen
       waagerecht auf halber Strecke - das reicht für eine Kurve ohne
       Knick und braucht keine Tangentenrechnung."""
    if rueckwaerts:
        punkte = list(reversed(punkte))
    teile = []
    for i in range(1, len(punkte)):
        x0, y0 = punkte[i - 1]
        x1, y1 = punkte[i]
        xm = (x0 + x1) / 2
        teile.append('C%.1f %.1f %.1f %.1f %.1f %.1f' % (xm, y0, xm, y1, x1, y1))
    return ' '.join(teile)


def band(r, nr, toene):
    """Ein Band: die Flaeche zwischen zwei Sinuskurven. Oben sitzt ein
       schmaler heller Kamm, nach unten faellt es ab. Jedes vierte Band
       ist ein Schatten statt eines Kamms - ohne die dunklen Taeler
       waescht sich die Flaeche aus und sieht aus wie Nebel, nicht wie
       Stoff."""
    tief, mitte, kamm = toene
    schatten = (nr % 4 == 3)
    y0 = r.uniform(-HOEHE * 0.25, HOEHE * 1.25)
    amp = r.uniform(34, 120)
    dicke = r.uniform(52, 210)
    phase = r.uniform(0, math.tau)
    welle = r.uniform(300, 720)
    neigung = r.uniform(-0.06, 0.06)

    oben = kurve(r, y0, amp, phase, welle)
    unten = [(x, y + dicke + x * neigung) for x, y in
             kurve(r, y0, amp * r.uniform(0.85, 1.1), phase + r.uniform(-.35, .35), welle)]

    pfad = ('M%.1f %.1f ' % oben[0] + glatt(oben)
            + ' L%.1f %.1f ' % unten[-1] + glatt(unten, rueckwaerts=True) + ' Z')

    if schatten:
        # Tal: dunkel an der Unterkante, oben durchsichtig.
        stops = ('    <stop offset="0" stop-color="%s" stop-opacity="0"/>\n'
                 '    <stop offset="1" stop-color="%s" stop-opacity="%.2f"/>'
                 % (tief, tief, r.uniform(0.34, 0.62)))
    else:
        # Kamm: ein schmaler heller Streifen an der Oberkante, dann Abfall.
        d = r.uniform(0.40, 0.82)
        stops = ('    <stop offset="0" stop-color="%s" stop-opacity="%.2f"/>\n'
                 '    <stop offset=".10" stop-color="%s" stop-opacity="%.2f"/>\n'
                 '    <stop offset=".46" stop-color="%s" stop-opacity="%.2f"/>\n'
                 '    <stop offset="1" stop-color="%s" stop-opacity="0"/>'
                 % (kamm, d, kamm, d * 0.62, mitte, d * 0.30, tief))

    return ('  <linearGradient id="v%d" x1="0" y1="0" x2="0" y2="1">\n%s\n'
            '  </linearGradient>' % (nr, stops),
            '  <path d="%s" fill="url(#v%d)"/>' % (pfad, nr))


def bild(name, toene):
    r = random.Random(20261218 + sum(ord(c) for c in name))
    tief, mitte, kamm = toene
    verlaeufe, pfade = [], []
    for i in range(BAENDER):
        v, p = band(r, i, toene)
        verlaeufe.append(v)
        pfade.append(p)
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %(b)d %(h)d"
     preserveAspectRatio="xMidYMid slice" role="presentation">
<defs>
  <linearGradient id="grund" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="%(mitte)s"/>
    <stop offset="1" stop-color="%(tief)s"/>
  </linearGradient>
  <radialGradient id="licht" cx=".68" cy=".22" r=".72">
    <stop offset="0" stop-color="%(kamm)s" stop-opacity=".30"/>
    <stop offset="1" stop-color="%(kamm)s" stop-opacity="0"/>
  </radialGradient>
%(verlaeufe)s
</defs>
<rect width="%(b)d" height="%(h)d" fill="url(#grund)"/>
<g transform="rotate(-11 %(mx).1f %(my).1f) scale(1.34) translate(%(vx).1f %(vy).1f)">
%(pfade)s
</g>
<rect width="%(b)d" height="%(h)d" fill="url(#licht)"/>
</svg>
''' % dict(b=BREITE, h=HOEHE, tief=tief, mitte=mitte, kamm=kamm,
           verlaeufe='\n'.join(verlaeufe), pfade='\n'.join(pfade),
           mx=BREITE / 2.0, my=HOEHE / 2.0,
           vx=-BREITE * 0.127, vy=-HOEHE * 0.127)


if __name__ == '__main__':
    import io, os
    for name, tief, mitte, kamm in TOENE:
        p = 'img/welle-%s.svg' % name
        io.open(p, 'w', encoding='utf-8').write(bild(name, (tief, mitte, kamm)))
        print('%-24s %5.1f KB' % (p, os.path.getsize(p) / 1024.0))
