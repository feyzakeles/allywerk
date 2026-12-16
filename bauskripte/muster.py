# -*- coding: utf-8 -*-
"""Erzeugt das Linienmuster für den Kopfbereich – selbst gerechnet, damit
keine fremde Lizenz daran hängt.

Das Motiv sind Höhenlinien eines Feldes aus mehreren weichen Zentren
(Metabälle). Wo zwei Zentren aneinanderstoßen, drängen sich die Linien –
genau der Blasen-Effekt der Vorlage, nur eben selbst gerechnet.

Gezeichnet wird mit Marching Squares: Für jede Zelle des Rasters wird
geprüft, welche Ecken über der Höhe liegen; daraus ergeben sich Strecken,
die anschließend zu durchgehenden Linien zusammengehängt werden.

    python3 bauskripte/muster.py        → img/linienmuster.svg
"""
import numpy as np
import io, os, math

BREITE, HOEHE = 1400, 1100
RASTER_X, RASTER_Y = 260, 204
STUFEN = 34

# Zentren: (x, y, Stärke, Radius) in Anteilen der Fläche. Von Hand gesetzt,
# damit links – wo der Text steht – mehr Ruhe herrscht als rechts.
ZENTREN = [
    (0.18, 0.22, 1.00, 0.30), (0.46, 0.12, 0.85, 0.24),
    (0.74, 0.20, 1.10, 0.31), (0.95, 0.46, 0.95, 0.27),
    (0.80, 0.74, 1.05, 0.29), (0.55, 0.92, 0.90, 0.26),
    (0.30, 0.66, 1.00, 0.28), (0.06, 0.88, 0.80, 0.24),
    (0.62, 0.48, 0.70, 0.20), (0.36, 0.40, 0.60, 0.17),
]

def feld():
    x = np.linspace(0, 1, RASTER_X)
    y = np.linspace(0, 1, RASTER_Y)
    X, Y = np.meshgrid(x, y)
    f = np.zeros_like(X)
    for cx, cy, stark, r in ZENTREN:
        d2 = (X - cx) ** 2 + ((Y - cy) * (HOEHE / BREITE)) ** 2
        f += stark * np.exp(-d2 / (2 * (r * 0.42) ** 2))
    return f

def strecken(f, hoehe):
    """Marching Squares: liefert Strecken als ((x1,y1),(x2,y2))."""
    aus = []
    ny, nx = f.shape
    def p(a, b, wa, wb):
        t = 0.0 if wb == wa else (hoehe - wa) / (wb - wa)
        t = min(max(t, 0.0), 1.0)
        return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    for j in range(ny - 1):
        for i in range(nx - 1):
            w = (f[j, i], f[j, i+1], f[j+1, i+1], f[j+1, i])
            e = ((i, j), (i+1, j), (i+1, j+1), (i, j+1))
            fall = sum((1 << k) for k in range(4) if w[k] > hoehe)
            if fall in (0, 15):
                continue
            kanten = {0:(e[0],e[1],w[0],w[1]), 1:(e[1],e[2],w[1],w[2]),
                      2:(e[2],e[3],w[2],w[3]), 3:(e[3],e[0],w[3],w[0])}
            schnitte = [k for k in range(4)
                        if (w[k] > hoehe) != (w[(k+1) % 4] > hoehe)]
            punkte = [p(*kanten[k]) for k in schnitte]
            for a in range(0, len(punkte) - 1, 2):
                aus.append((punkte[a], punkte[a+1]))
    return aus

def zu_linien(segs):
    """Strecken zu möglichst langen Linienzügen zusammenhängen.
    Von jedem Startpunkt wird in BEIDE Richtungen gelaufen – sonst zerfällt
    jede geschlossene Höhenlinie in zwei Hälften."""
    def s(pt):
        return (round(pt[0], 3), round(pt[1], 3))
    enden = {}
    for idx, (a, b) in enumerate(segs):
        enden.setdefault(s(a), []).append(idx)
        enden.setdefault(s(b), []).append(idx)
    benutzt = [False] * len(segs)

    def weiterlaufen(punkt, kette):
        while True:
            naechste = None
            for idx in enden.get(punkt, ()):
                if not benutzt[idx]:
                    naechste = idx
                    break
            if naechste is None:
                return
            benutzt[naechste] = True
            a, b = s(segs[naechste][0]), s(segs[naechste][1])
            punkt = b if a == punkt else a
            kette.append(punkt)

    linien = []
    for idx in range(len(segs)):
        if benutzt[idx]:
            continue
        benutzt[idx] = True
        a, b = s(segs[idx][0]), s(segs[idx][1])
        kette = [a, b]
        weiterlaufen(b, kette)
        rueck = []
        weiterlaufen(a, rueck)
        kette = list(reversed(rueck)) + kette
        if len(kette) > 2:
            linien.append(kette)
    return linien


def vereinfachen(kette, eps):
    """Punkte wegwerfen, die fast auf der Geraden liegen. eps ist eine
    Fläche in Bildpunkten – deshalb erst skalieren, dann vereinfachen."""
    if len(kette) < 3:
        return kette
    aus = [kette[0]]
    for i in range(1, len(kette) - 1):
        ax, ay = aus[-1]
        bx, by = kette[i]
        cx, cy = kette[i + 1]
        if abs((bx - ax) * (cy - ay) - (cx - ax) * (by - ay)) > eps:
            aus.append(kette[i])
    aus.append(kette[-1])
    return aus


def bauen():
    f = feld()
    lo, hi = float(f.min()), float(f.max())
    sx = BREITE / (RASTER_X - 1.0)
    sy = HOEHE / (RASTER_Y - 1.0)
    # Eine Linie je Höhe, mit mehreren Teilstücken – das spart gegenüber
    # einem <path> je Linienzug rund ein Drittel der Datei.
    pfade = []
    gesamt = 0
    for n in range(STUFEN):
        h = lo + (hi - lo) * (0.05 + 0.92 * n / (STUFEN - 1.0)) ** 1.4
        stuecke = []
        for kette in zu_linien(strecken(f, h)):
            kette = [(x * sx, y * sy) for x, y in kette]
            kette = vereinfachen(kette, 0.9)
            if len(kette) < 3:
                continue
            gesamt += 1
            stuecke.append('M' + 'L'.join('%d %d' % (round(x), round(y))
                                          for x, y in kette))
        if stuecke:
            pfade.append(''.join(stuecke))
    svg = io.StringIO()
    svg.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" '
              'preserveAspectRatio="xMidYMid slice" aria-hidden="true" '
              'focusable="false">' % (BREITE, HOEHE))
    svg.write('<g fill="none" stroke="#fff" stroke-width="1.2" '
              'stroke-linecap="round" stroke-linejoin="round">')
    for d in pfade:
        svg.write('<path d="%s"/>' % d)
    svg.write('</g></svg>')
    text = svg.getvalue()
    with open('img/linienmuster.svg', 'w', encoding='utf-8') as fh:
        fh.write(text)
    roh = len(text.encode('utf-8'))
    import gzip
    gz = len(gzip.compress(text.encode('utf-8'), 9))
    print('img/linienmuster.svg  %d Linienzüge in %d Pfaden'
          % (gesamt, len(pfade)))
    print('  roh %.0f KB, über die Leitung (gzip) %.0f KB' % (roh / 1024, gz / 1024))


if __name__ == '__main__':
    bauen()
