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

grund.save(SC + '/komposit.png')
grund.save('img/neu-bauen.jpg', 'JPEG', quality=86, optimize=True, progressive=True)
grund.save('img/neu-bauen.webp', 'WEBP', quality=82, method=6)
import os
for f in ('img/neu-bauen.jpg', 'img/neu-bauen.webp'):
    print('%-22s %6.1f kB' % (f, os.path.getsize(f)/1024.0))
