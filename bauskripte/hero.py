# -*- coding: utf-8 -*-
"""Baut den Kopfbereich der Startseite.

    python3 bauskripte/hero.py

Zentriert, gross, ohne Karten. Die Karten daneben ("buendel") sind am
18.12.2026 gefallen - vier Rechtecke neben der Ueberschrift, die vom
Satz ablenkten.

DAS VIDEO. Die bewegte Maske kommt als Videolage. Sie wird nur dann
eingesetzt, wenn die Datei auch im Verzeichnis liegt:

    img/hero-maske.webm     bevorzugt, kleiner
    img/hero-maske.mp4      Rueckfall fuer Safari-Fassungen ohne WebM
    img/hero-maske.jpg      das Standbild, poster=

Fehlt die mp4, steht im HTML kein <video>. Das ist Absicht: Ein
Video-Element, dessen Quelle 404 liefert, schickt bei jedem Aufruf eine
Anfrage ins Leere und schreibt einen Fehler in die Konsole - fuer eine
Zierde, die niemand sieht. Ohne Video traegt der Verlauf darunter die
Flaeche allein; er war vorher schon da und bleibt.

Nach dem Einlegen der Datei dieses Skript nochmal laufen lassen.
"""
import io, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

VIDEO = '''        <video class="hero__video" aria-hidden="true" tabindex="-1"
               autoplay muted loop playsinline preload="metadata"
               poster="img/hero-maske.jpg">
          <source src="img/hero-maske.webm" type="video/webm">
          <source src="img/hero-maske.mp4" type="video/mp4">
        </video>
'''

HERO = '''<section class="hero">
    <div class="bahn">
      <div class="hero__tafel">
        <!-- Der Bandverlauf. Eigene Ebene, damit er ziehen kann, ohne bei
             jedem Bild die ganze Tafel neu zu zeichnen: bewegt werden
             translate und scale, das erledigt der Compositor. -->
        <div class="hero__grund" aria-hidden="true"></div>
        <!-- Sternenhimmel, selbst gerechnet (bauskripte/sterne.py),
             damit keine fremde Lizenz daran haengt. Liegt ueber dem
             Licht, aber nach unten ausgeblendet: Dort, wo der Verlauf
             hell wird und der Text steht, sind keine Sterne. -->
        <div class="hero__sterne" aria-hidden="true"></div>
%(video)s        <!-- Der Leseschleier liegt ueber allem Bewegten und unter dem
             Text. Ohne ihn haengt der Kontrast der Ueberschrift davon ab,
             wo die Maske gerade steht - und das ist keine Zusage, die man
             geben kann. -->
        <div class="hero__schleier" aria-hidden="true"></div>
        <!-- Die Negativmaske: ein Kreis, der dem Zeiger folgt und
             umkehrt, was darunter liegt. Steht auf unsichtbar, bis das
             Skript sie freischaltet - ohne Maus und ohne JavaScript
             bleibt sie aus, statt irgendwo stehenzubleiben. Sie liegt
             ueber dem Text, sonst waere nur der Hintergrund umgekehrt. -->
        <div class="hero__maske" aria-hidden="true"></div>

        <div class="hero__mitte">
          <p class="hero__augen">Zug&auml;nglichkeit &middot; Auffindbarkeit &middot; K&ouml;ln</p>
          <!-- Zwei Zeilen, jede in einem eigenen Fenster: Beim Laden
               faehrt der Text von unten herein. Die Zeilen stehen fest
               im Markup, damit der Umbruch nicht vom Zufall der Breite
               abhaengt - ein halber Satz hinter der Kante saehe kaputt aus. -->
          <h1>
            <span class="hero__zeile"><span>Erreichbar f&uuml;r alle.</span></span>
            <span class="hero__zeile hero__zeile--soft"><span>Und auffindbar.</span></span>
          </h1>
          <p class="hero__unter">Websites, die sich mit Tastatur, Screenreader und Finger
             bedienen lassen &ndash; gepr&uuml;ft nach WCAG&nbsp;2.2&nbsp;AA, gebaut in K&ouml;ln.</p>
          <div class="hero__knoepfe">
            <a class="knopf knopf--voll" href="kontakt/">Jetzt starten <span aria-hidden="true">&rarr;</span></a>
            <a class="knopf knopf--hell" href="barrierefreiheit/#kurzcheck">Kurzcheck starten</a>
          </div>
        </div>

        <!-- Weiter-Hinweis. Die Tafel fuellt das Fenster; ohne ein Zeichen
             unten weiss niemand, dass es weitergeht. Ein echter Link auf
             den naechsten Abschnitt, kein blosses Sinnbild: Wer mit der
             Tastatur unterwegs ist, springt damit am Kopfbereich vorbei.
             Er wippt nicht - eine Dauerbewegung braeuchte wieder einen
             Anhalten-Knopf. Er hebt sich nur, wenn man ihn anfasst. -->
        <a class="hero__weiter" href="#ueber">
          <span>Weiter</span>
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m7 10 5 5 5-5"/></svg>
        </a>

      </div>
    </div>
  </section>'''


if __name__ == '__main__':
    da = os.path.exists('img/hero-maske.mp4') or os.path.exists('img/hero-maske.webm')
    neu = HERO % dict(video=VIDEO if da else '')

    p = 'index.html'
    s = io.open(p, encoding='utf-8').read()
    alt = re.search(r'<section class="hero">.*?\n  </section>', s, re.S).group(0)
    io.open(p, 'w', encoding='utf-8').write(s.replace(alt, neu, 1))
    print('Kopfbereich gebaut, Video: %s' % ('ja' if da else 'nein, Datei fehlt'))
