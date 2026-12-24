# -*- coding: utf-8 -*-
"""Aus Feyzas Freisteller (Gemini, 24.12.2026) wird das Bild fuer den
   Abschnitt 'Eine App, wenn sie etwas kann' auf /app/.

   Zu tun ist wenig: Der Grund ist schon weg, Alpha 0 ausserhalb des
   Handys, und der Uebergang an der Kante dauert zwei Pixel. Nachgesehen
   am 24.12.2026 - das Zwischenpixel traegt (68,68,68), also die dunkle
   Rahmenfarbe des Handys, keinen Rest vom grauen Grund.

   Zwei Dinge macht dieses Skript trotzdem:

   1. Zuschneiden auf das, was sichtbar ist. Die Rohdatei ist 756x1344,
      das Handy darin nur 579x1182 - der Rest sind leere Bildpunkte, die
      jeder Besucher mitladen wuerde.

   2. Die Farbe nach aussen fortschreiben. Wo Alpha 0 ist, steht in der
      Rohdatei noch Grau (119,116,112 und aehnlich). Sichtbar ist das
      nie, aber Skalieren und WebP rechnen mit diesen Zahlen weiter und
      ziehen sie als grauen Saum in die halbdurchsichtige Kante. Deshalb
      wird die Randfarbe des Handys ein paar Pixel nach aussen
      fortgeschrieben, bevor gespeichert wird.
"""
import io, os, sys
from PIL import Image, ImageFilter

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.dirname(HIER)
ROH = os.path.join(HIER, 'app-fahrt-roh.png')
ZIEL = os.path.join(WURZEL, 'img', 'app-fahrt')

# Wie weit die Farbe nach aussen fortgeschrieben wird. Zwei Pixel
# reichen fuer die Kante; drei sind die Sicherheitsmarge fuers
# Verkleinern im Browser.
SAUM = 3

# Ab welchem Alpha ein Pixel als sichtbar gilt. Null geht nicht: Ueber
# die ganze Rohdatei liegen vereinzelte Pixel mit Alpha 1 bis 8
# verstreut, die man nicht sieht - mit Schwelle 0 umfasst der Zuschnitt
# deshalb das ganze Bild und schneidet gar nichts weg. Nachgemessen:
# mit 8 ergibt sich der Kasten des Handys, 579x1182.
SCHWELLE = 8


def farbe_fortschreiben(im):
    """Schreibt die Farbe undurchsichtiger Pixel nach aussen in den
       durchsichtigen Bereich. Alpha bleibt unberuehrt - es aendert sich
       nur, womit der Encoder an der Kante rechnet."""
    r, g, b, a = im.split()
    innen = a.point(lambda v: 255 if v > SCHWELLE else 0)
    for _ in range(SAUM):
        farbe = Image.merge('RGB', (r, g, b))
        # MaxFilter zieht Farbe und Maske um je ein Pixel nach aussen.
        # Uebernommen wird die gewachsene Farbe nur dort, wo bisher
        # nichts stand - innen bleibt alles, wie es ist.
        gewachsen = farbe.filter(ImageFilter.MaxFilter(3))
        aussen = innen.point(lambda v: 255 - v)
        r, g, b = Image.composite(gewachsen, farbe, aussen).split()
        innen = innen.filter(ImageFilter.MaxFilter(3))
    return Image.merge('RGBA', (r, g, b, a))


def main():
    if not os.path.exists(ROH):
        sys.exit('fehlt: ' + ROH)
    im = Image.open(ROH).convert('RGBA')
    roh = im.size

    kasten = im.split()[3].point(lambda v: 255 if v > SCHWELLE else 0).getbbox()
    im = im.crop(kasten)
    im = farbe_fortschreiben(im)

    # WebP traegt die Darstellung, das PNG ist nur die Rueckfallebene.
    # Ungezaehlt waere es zehnmal so gross wie das WebP; mit 256 Farben
    # bleibt es brauchbar, weil die Flaechen in der Oberflaeche flach
    # sind. Der Verlauf dahinter ist ohnehin durchsichtig.
    im.save(ZIEL + '.webp', quality=92, method=6)
    im.quantize(colors=256, method=Image.FASTOCTREE).save(ZIEL + '.png',
                                                          optimize=True)

    print('roh       %dx%d' % roh)
    print('zugeschnitten %dx%d  (Kasten %s)' % (im.size + (kasten,)))
    for e in ('.png', '.webp'):
        print('%-22s %7d Bytes' % (os.path.basename(ZIEL + e),
                                   os.path.getsize(ZIEL + e)))


if __name__ == '__main__':
    main()
