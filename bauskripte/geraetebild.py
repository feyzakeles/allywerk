# -*- coding: utf-8 -*-
"""Setzt echte Aufnahmen von allywerk.de in die beiden Geraete des
   Mockups.

   Die Ecken der Schirme sind aus dem Bild gemessen, nicht geraten:
   Der Inhalt ist marineblau (mehr Blau als Rot), der Rahmen ist
   neutral schwarz - daran laesst sich die Kante finden. Aus je vier
   Kanten, als Gerade ausgeglichen, kommen die vier Ecken als
   Schnittpunkte.

   Ausgangsbild ist bauskripte/neu-bauen-roh.jpg, das unveraenderte Mockup.
   Ergebnis ist img/neu-bauen.{jpg,webp}."""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, sys
SC = sys.argv[1]

LAPTOP  = [(122.7, 96.6), (907.6, 121.9), (971.1, 580.7), (175.4, 604.7)]
HANDY   = (892, 228, 1118, 708)     # Schirm des Handys
KOERPER = (875, 212, 1134, 723)     # Gehaeuse, bleibt beim Laptop frei
INSEL   = (966, 233, 1042, 259)     # Kamerainsel
LEISTE  = 32                        # Statusleiste im Handyschirm


def beiwerte(ziel, quelle):
    """Koeffizienten fuer Image.PERSPECTIVE: Ausgabe -> Eingabe."""
    m = []
    for (zx, zy), (qx, qy) in zip(ziel, quelle):
        m.append([zx, zy, 1, 0, 0, 0, -qx*zx, -qx*zy])
        m.append([0, 0, 0, zx, zy, 1, -qy*zx, -qy*zy])
    A = np.array(m, dtype=float)
    B = np.array(quelle, dtype=float).reshape(8)
    return np.linalg.solve(A.T @ A, A.T @ B)


def licht(groesse, ecken):
    """Ein schwacher Schein von links oben nach rechts unten. Ohne ihn
       sieht der eingesetzte Schirm aus wie aufgeklebt: Das Foto hat
       ueberall ein Gefaelle, eine Bildschirmaufnahme nirgends."""
    W, H = groesse
    xs = np.linspace(0, 1, W)[None, :]
    ys = np.linspace(0, 1, H)[:, None]
    # oben heller als unten, links eine Spur heller als rechts
    g = 1.06 - 0.13 * ys - 0.03 * xs
    # ein schmaler Streifen quer darueber
    band = np.exp(-((xs * 0.8 + ys - 0.55) ** 2) / 0.02) * 0.05
    return np.clip(g + band, 0, 2)


grund = Image.open('bauskripte/neu-bauen-roh.jpg').convert('RGB')
W, H = grund.size

# ---------------------------------------------------------------- Laptop
gross = Image.open(SC + '/schirm-gross.png').convert('RGB')
gw, gh = gross.size
k = beiwerte(LAPTOP, [(0, 0), (gw, 0), (gw, gh), (0, gh)])
warp = gross.transform((W, H), Image.PERSPECTIVE, k, Image.BICUBIC)
# Das Foto ist weich, eine Bildschirmaufnahme ist es nicht. Ohne diesen
# Hauch Unschaerfe faellt der Schirm aus dem Bild heraus.
warp = warp.filter(ImageFilter.GaussianBlur(0.45))
warp = Image.fromarray(np.clip(np.asarray(warp, float) * licht((W, H), LAPTOP)[:, :, None],
                               0, 255).astype('uint8'))

maske = Image.new('L', (W, H), 0)
ImageDraw.Draw(maske).polygon(LAPTOP, fill=255)
loch = Image.new('L', (W, H), 0)
ImageDraw.Draw(loch).rounded_rectangle(KOERPER, radius=36, fill=255)
loch = loch.filter(ImageFilter.GaussianBlur(1.2))
maske = Image.fromarray(np.minimum(np.asarray(maske, int),
                                   255 - np.asarray(loch, int)).astype('uint8'))
maske = maske.filter(ImageFilter.GaussianBlur(0.8))
grund.paste(warp, (0, 0), maske)

# ---------------------------------------------------------------- Handy
# Oben eine Statusleiste, sonst laeuft der Seitenkopf unter der
# Kamerainsel durch. Auf einem echten Geraet faengt der Inhalt auch
# erst darunter an. Die Farbe ist aus der Aufnahme genommen, nicht
# gesetzt - so passt sie zum Verlauf dahinter.
handy = Image.open(SC + '/schirm-handy.png').convert('RGB')
hw = HANDY[2] - HANDY[0]; hh = HANDY[3] - HANDY[1]
oben = tuple(np.asarray(handy, float)[:4].mean(axis=(0, 1)).astype(int))
inhalt = handy.resize((hw, hh - LEISTE), Image.LANCZOS)
voll = Image.new('RGB', (hw, hh), oben)
voll.paste(inhalt, (0, LEISTE))
voll = voll.filter(ImageFilter.GaussianBlur(0.35))
voll = Image.fromarray(np.clip(np.asarray(voll, float) * licht((hw, hh), None)[:, :, None],
                               0, 255).astype('uint8'))

hm = Image.new('L', (hw, hh), 0)
ImageDraw.Draw(hm).rounded_rectangle((0, 0, hw-1, hh-1), radius=24, fill=255)
hm = hm.filter(ImageFilter.GaussianBlur(0.8))
grund.paste(voll, (HANDY[0], HANDY[1]), hm)

# Die Kamerainsel wieder darueber - sonst waere das Handy ein Rechteck.
ImageDraw.Draw(grund).rounded_rectangle(INSEL, radius=13, fill=(8, 8, 10))


# ------------------------------------------------------- Hintergrund weg
import cv2

roh = cv2.imread('bauskripte/neu-bauen-roh.jpg')
mauer = roh.copy()
cv2.fillConvexPoly(mauer, np.array(LAPTOP, np.int32), (0, 0, 255))
# Das Handy ein Stueck nach innen zumauern - die wahre Aussenkante soll
# die Fuellung selbst finden, samt ihrer runden Ecken.
cv2.rectangle(mauer, (886, 224), (1123, 712), (0, 0, 255), -1)

m = np.zeros((H + 2, W + 2), np.uint8)
flagge = (4 | cv2.FLOODFILL_MASK_ONLY | (255 << 8) | cv2.FLOODFILL_FIXED_RANGE)
rand = ([(x, 2) for x in range(4, W, 20)] + [(x, H - 3) for x in range(4, W, 20)] +
        [(2, y) for y in range(4, H, 20)] + [(W - 3, y) for y in range(4, H, 20)])
for saat in rand:
    if m[saat[1] + 1, saat[0] + 1] == 0:
        cv2.floodFill(mauer.copy(), m, saat, 255, (34,)*3, (34,)*3, flagge)
vorne = (m[1:-1, 1:-1] == 0).astype(np.uint8)

# Einzelne Sprenkel im Grund sind keine Geraete.
n, teile, stat, _ = cv2.connectedComponentsWithStats(vorne, 8)
vorne = np.zeros_like(vorne)
for i in range(1, n):
    if stat[i, cv2.CC_STAT_AREA] > 1500:
        vorne[teile == i] = 1
vorne = cv2.morphologyEx(vorne, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
# Ein Pixel schmaler, dann weich: Sonst bleibt ringsum ein grauer Saum
# vom alten Grund stehen.
vorne = cv2.erode(vorne, np.ones((3, 3), np.uint8))
alpha = cv2.GaussianBlur(vorne * 255.0, (0, 0), 0.7)

bild = grund.convert('RGBA')
bild.putalpha(Image.fromarray(alpha.astype('uint8')))

# Eng zuschneiden: Der leere Rand kostet nur Bytes, und auf der Seite
# soll das Geraet die Breite fuellen, nicht ein Rahmen aus Nichts.
kasten = bild.getbbox()
bild = bild.crop(kasten)
print('zugeschnitten auf %s (vorher %s)' % (bild.size, (W, H)))

bild.save(SC + '/komposit.png')
bild.save('img/neu-bauen.webp', 'WEBP', quality=84, method=6)
# Der Rueckfall fuer Browser ohne webp. Mit allen Farben waeren es
# 669 kB, mit 256 sind es 66 - und bei 502 px Anzeigebreite, so breit
# steht das Bild auf der Seite, ist kein Unterschied zu sehen.
bild.quantize(colors=256, method=Image.FASTOCTREE,
              dither=Image.FLOYDSTEINBERG).save('img/neu-bauen.png', optimize=True)
import os
for f in ('img/neu-bauen.webp', 'img/neu-bauen.png'):
    print('%-22s %6.1f kB' % (f, os.path.getsize(f)/1024.0))
