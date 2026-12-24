# -*- coding: utf-8 -*-
"""Setzt echte Aufnahmen von allywerk.de in die beiden Geraete des
   Mockups.

   Die Ecken der Schirme sind aus dem Bild gemessen, nicht geraten:
   Der Inhalt ist marineblau (mehr Blau als Rot), der Rahmen ist
   neutral schwarz - daran laesst sich die Kante finden. Aus je vier
   Kanten, als Gerade ausgeglichen, kommen die vier Ecken als
   Schnittpunkte. Die Masse unten stammen aus dieser Messung.

   Ausgangsbild ist bauskripte/neu-bauen-roh.png: das Mockup aus dem
   Bildmodell, von Feyza schon freigestellt. Der Alphakanal bleibt
   unangetastet - es wird nur in die Schirme hineingemalt, und die
   sind ohnehin undurchsichtig. Ergebnis ist img/neu-bauen.{webp,png}.

   Aufruf aus dem Wurzelverzeichnis:

       python3 bauskripte/geraetebild.py <ordner>

   In <ordner> muessen zwei Aufnahmen von allywerk.de liegen:

       schirm-gross.png   1600 x 1000, helles Thema, ganz oben
       schirm-handy.png    390 x  844, helles Thema, ganz oben

   Beide ohne das Einwilligungsbanner (#statistik-banner) und ohne den
   schwebenden Knopf (.schwebe) - beides gehoert nicht ins Bild. Das
   Seitenverhaeltnis der Aufnahmen entspricht dem der beiden Schirme;
   wer andere Masse nimmt, verzerrt.
"""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, os, sys

SC = sys.argv[1] if len(sys.argv) > 1 else '.'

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


def licht(groesse):
    """Ein schwacher Schein von links oben nach rechts unten. Ohne ihn
       sieht der eingesetzte Schirm aus wie aufgeklebt: Das Bild hat
       ueberall ein Gefaelle, eine Bildschirmaufnahme nirgends."""
    W, H = groesse
    xs = np.linspace(0, 1, W)[None, :]
    ys = np.linspace(0, 1, H)[:, None]
    g = 1.06 - 0.13 * ys - 0.03 * xs
    band = np.exp(-((xs * 0.8 + ys - 0.55) ** 2) / 0.02) * 0.05
    return np.clip(g + band, 0, 2)


roh = Image.open('bauskripte/neu-bauen-roh.png').convert('RGBA')
W, H = roh.size
durchsicht = roh.getchannel('A')
grund = roh.convert('RGB')

# ---------------------------------------------------------------- Laptop
gross = Image.open(os.path.join(SC, 'schirm-gross.png')).convert('RGB')
gw, gh = gross.size
k = beiwerte(LAPTOP, [(0, 0), (gw, 0), (gw, gh), (0, gh)])
warp = gross.transform((W, H), Image.PERSPECTIVE, k, Image.BICUBIC)
# Das Mockup ist weich, eine Bildschirmaufnahme ist es nicht. Ohne
# diesen Hauch Unschaerfe faellt der Schirm aus dem Bild heraus.
warp = warp.filter(ImageFilter.GaussianBlur(0.45))
warp = Image.fromarray(np.clip(np.asarray(warp, float) * licht((W, H))[:, :, None],
                               0, 255).astype('uint8'))

maske = Image.new('L', (W, H), 0)
ImageDraw.Draw(maske).polygon(LAPTOP, fill=255)
# Das Handy steht davor und muss frei bleiben.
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
handy = Image.open(os.path.join(SC, 'schirm-handy.png')).convert('RGB')
hw = HANDY[2] - HANDY[0]; hh = HANDY[3] - HANDY[1]
oben = tuple(np.asarray(handy, float)[:4].mean(axis=(0, 1)).astype(int))
voll = Image.new('RGB', (hw, hh), oben)
voll.paste(handy.resize((hw, hh - LEISTE), Image.LANCZOS), (0, LEISTE))
voll = voll.filter(ImageFilter.GaussianBlur(0.35))
voll = Image.fromarray(np.clip(np.asarray(voll, float) * licht((hw, hh))[:, :, None],
                               0, 255).astype('uint8'))
hm = Image.new('L', (hw, hh), 0)
ImageDraw.Draw(hm).rounded_rectangle((0, 0, hw-1, hh-1), radius=24, fill=255)
hm = hm.filter(ImageFilter.GaussianBlur(0.8))
grund.paste(voll, (HANDY[0], HANDY[1]), hm)

# Die Kamerainsel wieder darueber - sonst waere das Handy ein Rechteck.
ImageDraw.Draw(grund).rounded_rectangle(INSEL, radius=13, fill=(8, 8, 10))

# ------------------------------------------------------- fertig machen
bild = grund.convert('RGBA')
# Fast durchsichtige Reste wegnehmen: Der Freisteller laesst ringsum
# Pixel mit Alpha 1 bis 7 stehen. Zu sehen sind sie nicht, aber sie
# zaehlen fuer getbbox() - der Zuschnitt waere sonst 145 px zu hoch.
a = np.asarray(durchsicht, int)
bild.putalpha(Image.fromarray(np.where(a < 8, 0, a).astype('uint8')))
# Eng zuschneiden: Der leere Rand kostet nur Bytes, und auf der Seite
# soll das Geraet die Breite fuellen, nicht ein Rahmen aus Nichts.
bild = bild.crop(bild.getbbox())
print('zugeschnitten auf %s (vorher %s)' % (bild.size, (W, H)))

bild.save(os.path.join(SC, 'komposit.png'))
bild.save('img/neu-bauen.webp', 'WEBP', quality=84, method=6)
# Der Rueckfall fuer Browser ohne webp. Mit allen Farben waeren es
# ueber 600 kB, mit 256 sind es rund 70 - und bei 502 px Anzeigebreite,
# so breit steht das Bild auf der Seite, ist kein Unterschied zu sehen.
bild.quantize(colors=256, method=Image.FASTOCTREE,
              dither=Image.FLOYDSTEINBERG).save('img/neu-bauen.png', optimize=True)
for f in ('img/neu-bauen.webp', 'img/neu-bauen.png'):
    print('%-22s %6.1f kB' % (f, os.path.getsize(f)/1024.0))
