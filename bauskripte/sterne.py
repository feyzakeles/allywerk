# -*- coding: utf-8 -*-
"""Rechnet den Sternenhimmel für den Kopfbereich.

    python3 bauskripte/sterne.py        → img/sterne.svg

Warum selbst gerechnet und nicht das Bild aus der Vorlage: Dasselbe wie
beim Linienmuster und beim Bandverlauf. Ein Sternenfoto von einer
Stockseite hängt an einer Lizenz, und niemand kann später nachsehen,
welcher. Hier steht jeder Punkt in dieser Datei.

Der Zufall hat einen festen Startwert. Dieselbe Datei kommt bei jedem
Lauf heraus – sonst stünde nach jedem Bauen eine andere Datei im
Verzeichnis, und man sähe im Diff nie, ob sich etwas Wesentliches
geändert hat.

Die Sterne sind nicht gleichmäßig gestreut: Es gibt ein paar dichtere
Nester, dazwischen Lücken. Gleichverteilung sieht aus wie Rauschen,
nicht wie Himmel.
"""
import math
import random

BREITE, HOEHE = 1600, 900
NESTER = 9          # Stellen, an denen es dichter wird
ZAHL = 680          # Sterne insgesamt


def sterne():
    r = random.Random(20261217)
    mitten = [(r.uniform(0, BREITE), r.uniform(0, HOEHE)) for _ in range(NESTER)]
    raus = []
    for i in range(ZAHL):
        # Zwei Drittel der Sterne sammeln sich um ein Nest, der Rest
        # steht frei – das gibt die ungleiche Streuung.
        if i % 3:
            mx, my = mitten[r.randrange(NESTER)]
            streu = r.gauss(0, 190)
            winkel = r.uniform(0, math.tau)
            x = mx + math.cos(winkel) * streu
            y = my + math.sin(winkel) * streu * .72
        else:
            x, y = r.uniform(0, BREITE), r.uniform(0, HOEHE)
        if not (0 <= x <= BREITE and 0 <= y <= HOEHE):
            continue
        # Wenige große, viele winzige. Die dritte Potenz drückt die
        # Verteilung nach unten.
        gr = .55 + 1.35 * r.random() ** 3
        deck = .30 + .70 * r.random() ** 2
        raus.append((x, y, gr, deck))
    return raus


def bauen():
    teile = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" '
             'width="%d" height="%d">' % (BREITE, HOEHE, BREITE, HOEHE)]
    teile.append('<rect width="%d" height="%d" fill="none"/>' % (BREITE, HOEHE))
    for x, y, gr, deck in sterne():
        teile.append('<circle cx="%.1f" cy="%.1f" r="%.2f" fill="#e8ddff" opacity="%.2f"/>'
                     % (x, y, gr, deck))
    teile.append('</svg>')
    return '\n'.join(teile)


if __name__ == '__main__':
    inhalt = bauen()
    with open('img/sterne.svg', 'w', encoding='utf-8') as fh:
        fh.write(inhalt)
    print('img/sterne.svg  %d Sterne, %d Bytes'
          % (inhalt.count('<circle'), len(inhalt.encode('utf-8'))))
