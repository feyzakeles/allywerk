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


def geraete_trennen(im):
    """Die beiden Geraete einzeln. Gesucht werden senkrechte Spalten, in
       denen kein einziger sichtbarer Punkt steht - dazwischen liegen
       die Geraete. Gemessen am 24.12.2026: 0..337 und 446..783.

       Zwei Dateien statt einer, damit sie nacheinander erscheinen
       koennen (siehe .appschau__bild in stil.css). Nebenbei laedt ein
       Besucher auf dem Telefon nur das, was er sieht."""
    a = im.split()[3]
    spalten = [any(a.getpixel((x, y)) > SCHWELLE for y in range(0, im.size[1], 3))
               for x in range(im.size[0])]
    teile, drin = [], False
    for x, v in enumerate(spalten):
        if v and not drin:
            anfang, drin = x, True
        elif not v and drin:
            teile.append((anfang, x)); drin = False
    if drin:
        teile.append((anfang, im.size[0]))
    return [im.crop((x0, 0, x1, im.size[1])) for x0, x1 in teile], teile


def doppelt(bild):
    """Die doppelte Groesse fuer feine Schirme.

       **Das erfindet keine Einzelheiten.** Die Datei hat 337 Punkte je
       Geraet, mehr steckt nicht darin. Es geht allein darum, *wer*
       hochrechnet: Dargestellt werden 226 bis 267 CSS-Pixel, auf einem
       Zweifach-Schirm also 452 bis 534 echte Punkte - der Browser
       rechnet also ohnehin hoch, und zwar glatt. Lanczos trifft Kanten
       besser, und ein Hauch Nachschaerfen holt zurueck, was jede
       Interpolation weichzeichnet. Flaechige Oberflaechen mit klaren
       Kanten vertragen das gut; ein Foto von einem Gesicht nicht.

       Zahlen gemessen, nicht geraten (siehe README): Radius 1,0,
       60 Prozent, Schwelle 2 - darueber bekamen die Knopfkanten einen
       hellen Saum."""
    gross = bild.resize((bild.size[0] * 2, bild.size[1] * 2), Image.LANCZOS)
    # Nur die Farbe schaerfen, nicht das Alpha: Ein geschaerftes Alpha
    # gibt eine ausgefranste Silhouette.
    r, g, b, a = gross.split()
    farbe = Image.merge('RGB', (r, g, b)).filter(
        ImageFilter.UnsharpMask(radius=1.0, percent=60, threshold=2))
    return Image.merge('RGBA', farbe.split() + (a,))


def sichern(bild, ziel):
    # WebP traegt die Darstellung, das PNG ist nur die Rueckfallebene.
    # Ungezaehlt waere es zehnmal so gross wie das WebP; mit 256 Farben
    # bleibt es brauchbar, weil die Flaechen in der Oberflaeche flach
    # sind. Der Verlauf dahinter ist ohnehin durchsichtig.
    #
    # q92 ist gemessen, nicht geraten: ueber die sichtbaren Punkte
    # gerechnet bringt q96 noch 0,3 dB und kostet 19 KB mehr.
    bild.save(ziel + '.webp', quality=92, method=6)
    bild.quantize(colors=256, method=Image.FASTOCTREE).save(ziel + '.png',
                                                            optimize=True)
    # Die doppelte Groesse gibt es nur als WebP. Als PNG waere sie die
    # Rueckfallebene einer Rueckfallebene - und viermal so viele Punkte
    # kosten dort am meisten. q82 statt q92: Das Bild ist ohnehin
    # interpoliert, da traegt ein hoeherer Wert nichts mehr.
    gross = doppelt(bild)
    gross.save(ziel + '-2x.webp', quality=82, method=6)
    for e, b in (('.webp', bild), ('.png', bild), ('-2x.webp', gross)):
        print('  %-20s %4dx%-4d %7d Bytes'
              % (os.path.basename(ziel + e), b.size[0], b.size[1],
                 os.path.getsize(ziel + e)))


def main():
    if not os.path.exists(ROH):
        sys.exit('fehlt: ' + ROH)
    im = Image.open(ROH).convert('RGBA')
    roh = im.size

    kasten = im.split()[3].point(lambda v: 255 if v > SCHWELLE else 0).getbbox()
    im = im.crop(kasten)
    im = farbe_fortschreiben(im)

    print('roh           %dx%d' % roh)
    print('zugeschnitten %dx%d  (Kasten %s)' % (im.size + (kasten,)))

    geraete, lagen = geraete_trennen(im)
    if len(geraete) != 2:
        sys.exit('erwartet werden zwei Geraete, gefunden: %d %s'
                 % (len(geraete), lagen))
    for nr, (bild, lage) in enumerate(zip(geraete, lagen), 1):
        print('Geraet %d  Spalten %d..%d' % (nr, lage[0], lage[1]))
        sichern(bild, '%s-%d' % (ZIEL, nr))


if __name__ == '__main__':
    main()
