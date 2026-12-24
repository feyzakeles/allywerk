# -*- coding: utf-8 -*-
"""Die beiden App-Bildschirme auf /app/ als Markup statt als Foto.

   Warum nicht das Bild: Ein Foto hat so viele Bildpunkte, wie es hat.
   Gemessen am 24.12.2026 waren es 337 je Geraet - gross genug fuer
   167 bis 204 px Darstellung, darueber wird es weich. Und bewegen
   kann sich darin gar nichts. Feyza wollte beides: schaerfer und
   animiert (Vorlage war ein Dribbble-Video). Beides zusammen gibt es
   nur, wenn die Oberflaeche aus Elementen besteht.

   Alles darin haengt an einer einzigen Zahl, der Geraetebreite: Die
   Schriftgroesse des Geraets wird daraus gerechnet, alle Masse im
   Inneren stehen in `em`. Ein Geraet laesst sich damit beliebig gross
   ziehen, ohne dass etwas verrutscht.

   **Die App gibt es nicht.** Sie ist ein Entwurf, kein Kundenprojekt;
   Strecke und Zahlen sind erfunden. Jedes Geraet traegt deshalb
   role="img" mit einer Beschreibung, die das sagt - und der Inhalt
   darin wird fuer Screenreader nicht einzeln vorgelesen. Sechzig
   Bruchstuecke waeren dort kein Gewinn.

   `app-stufe` heisst die Klasse der Teile, die nacheinander kommen -
   **nicht** `halt`. Die gehoert der Prozessspur: Alles mit `halt` wird
   unter `js-weg` global unsichtbar und wartet auf `halt--da`, das
   js/weg.js nur innerhalb einer Spur setzt. Hier bliebe es unsichtbar
   haengen, und genau das darf nie passieren.

   Die Farben sind nicht die der Vorlage: Deren Gruen und Orange sind
   durch Allywerks Teal und einen warmen Ton ersetzt, so wie beim
   Redaktions-Dashboard auf /webdesign/. Eine fremde Palette mitten auf
   der Seite saehe aus wie ein Fremdkoerper.
"""

# ------------------------------------------------------------ Zeichen
# Alle 24x24, gestrichelt wie die uebrigen Zeichen der Seite
# (fill:none, stroke:currentColor). SINNBILD in bauen.py bleibt
# unberuehrt - das sind die Zeichen der Leistungsraster, und ein Bus
# gehoert dort nicht hinein.
ZEICHEN = {
 'auto':   'M5 16.5h14M6.5 16.5v1.6M17.5 16.5v1.6'
           'M4.6 16.5l1-4.4a2 2 0 0 1 2-1.6h8.8a2 2 0 0 1 2 1.6l1 4.4z'
           'M7 13.8h1.2M15.8 13.8H17',
 'zapf':   'M5 20V6a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v14M4 20h10'
           'M6.5 8.5h5M15 9l2.2 2.2v6a1.6 1.6 0 0 0 3.2 0V13',
 'kreis':  'M12 12m-6.6 0a6.6 6.6 0 1 0 13.2 0a6.6 6.6 0 1 0-13.2 0',
 'pfeil':  'M20.5 3.5 10.5 20l-1.7-7-7-1.7z',
 'ort':    'M12 21s6.3-6 6.3-10.2A6.3 6.3 0 0 0 5.7 10.8C5.7 15 12 21 12 21z'
           'M12 12.5m-2.1 0a2.1 2.1 0 1 0 4.2 0a2.1 2.1 0 1 0-4.2 0',
 'ziel':   'M12 12m-7.4 0a7.4 7.4 0 1 0 14.8 0a7.4 7.4 0 1 0-14.8 0'
           'M12 12m-2.3 0a2.3 2.3 0 1 0 4.6 0a2.3 2.3 0 1 0-4.6 0'
           'M12 1.8v3.2M12 19v3.2M1.8 12h3.2M19 12h3.2',
 'zurueck':'M14.5 5 8 12l6.5 7',
 'weiter': 'M5 12h13.5M13 6.5 18.5 12 13 17.5',
 'bus':    'M5 5.5h14v10.5H5zM5 10.5h14M7.6 16v1.8M16.4 16v1.8'
           'M7.4 13.4h1.1M15.5 13.4h1.1M8.5 8h7',
 'bahn':   'M6.5 4.5h11v9.5h-11zM6.5 9.5h11M9 11.9h.1M15 11.9h.1'
           'M8 14 6 18.5M16 14l2 4.5M7.5 17h9',
 'rad':    'M6 16m-3.4 0a3.4 3.4 0 1 0 6.8 0a3.4 3.4 0 1 0-6.8 0'
           'M18 16m-3.4 0a3.4 3.4 0 1 0 6.8 0a3.4 3.4 0 1 0-6.8 0'
           'M6 16l4.2-7.5L14 16M10.2 8.5h4.3l3.5 7.5M9 6.6h3',
 'baum':   'M12 20v-5.4M12 14.6 8.4 11M12 14.6 15.6 11'
           'M12 3.2 6.6 11.4h10.8z',
}


def zeichen(name, klasse='app-zeichen'):
    return ('<svg class="%s" viewBox="0 0 24 24" aria-hidden="true" '
            'focusable="false"><path d="%s"/></svg>' % (klasse, ZEICHEN[name]))


# ------------------------------------------------------------- Karte
# Ein angedeuteter Stadtplan, selbst gerechnet wie der Sternenhimmel
# und die Verlaeufe. Keine echten Strassen - es ist eine Skizze.
PLAN = '''<svg class="app-plan" viewBox="0 0 200 104" aria-hidden="true"
                 focusable="false" preserveAspectRatio="xMidYMid slice">
              <rect width="200" height="104" class="app-plan__grund"/>
              <path class="app-plan__gruen" d="M18 16h44v30H18zM132 60h52v34h-52z"/>
              <path class="app-plan__wasser" d="M168 0c-6 16 4 24 0 40"/>
              <path class="app-plan__strasse"
                    d="M0 52h200M0 22h200M0 82h200M38 0v104M96 0v104M150 0v104"/>
              <path class="app-plan__weg"
                    d="M46 84 70 70l14 10 22-22 18 6 20-30"/>
            </svg>'''


def stift(nr, x, y):
    """Ein Kartenstift an einer Stelle in Prozent."""
    return ('<span class="app-stift app-stift--%d" style="left:%s%%;top:%s%%">%s</span>'
            % (nr, x, y, zeichen('ort', 'app-stift__bild')))


# -------------------------------------------------- Bildschirm 1 von 2
EINS = '''<div class="geraet geraet--1" role="img" aria-label="%(alt)s">
          <span class="geraet__insel" aria-hidden="true"></span>
          <div class="schirm">
            <div class="schirm__uhr" aria-hidden="true"><span>09:41</span>
              <span class="schirm__anzeigen"><i></i><i></i><i></i></span></div>
            <div class="schirm__kopf" aria-hidden="true">
              %(zurueck)s
              <span class="schirm__titel">Fahrt erfassen<small>Schritt 1 von 2</small></span>
            </div>
            <div class="schirm__inhalt" aria-hidden="true">
              <div class="app-feldgruppe">
                <span class="app-wahl app-wahl--an">%(auto)s PKW</span>
                <span class="app-zwei">
                  <span class="app-wahl">%(zapf)s Benzin</span>
                  <span class="app-wahl">%(kreis)s Diesel</span>
                </span>
              </div>
              <div class="app-reiter">
                <span class="app-reiter__an">Standort</span><span>Kilometer</span><span>GPS</span>
              </div>
              <p class="app-marke">Start</p>
              <span class="app-feld">%(pfeil)s Mein Standort %(ziel)s</span>
              <span class="app-feld app-feld--leer">%(ort)s Zielort eingeben</span>
              <div class="app-plankarte">
                <span class="app-plan__rahmen">%(plan)s%(stift1)s%(stift2)s</span>
                <span class="app-werte"><b>28 km</b><span><b>6,4</b> L&#8201;/&#8201;100 km</span></span>
                <span class="app-regler"><i></i></span>
              </div>
            </div>
            <div class="schirm__fuss" aria-hidden="true">
              <span class="app-knopf">Aussto&szlig; berechnen %(weiter)s</span>
            </div>
          </div>
          <span class="geraet__strich" aria-hidden="true"></span>
        </div>'''


# -------------------------------------------------- Bildschirm 2 von 2
ZEILE = '''<span class="app-zeile app-stufe" style="--i:%(i)d">
                  <span class="app-zeile__bild">%(zeichen)s</span>
                  <span class="app-zeile__wort">
                    <span class="app-zeile__name">%(wort)s</span>
                    <span class="app-zeile__wert"><b>%(wert)s</b>&#8239;kg CO<sub>2</sub>
                      <i>(%(minus)s)</i></span>%(dazu)s</span>
                  <span class="app-marke app-marke--gut">%(badge)s</span>
                </span>'''


def zeile(i, name, wort, wert, minus, badge, dazu=''):
    return ZEILE % dict(i=i, zeichen=zeichen(name), wort=wort, wert=wert,
                        minus=minus, badge=badge,
                        dazu=('<em>%s</em>' % dazu) if dazu else '')


ZWEI = '''<div class="geraet geraet--2" role="img" aria-label="%(alt)s">
          <span class="geraet__insel" aria-hidden="true"></span>
          <div class="schirm">
            <div class="schirm__uhr" aria-hidden="true"><span>09:41</span>
              <span class="schirm__anzeigen"><i></i><i></i><i></i></span></div>
            <div class="schirm__kopf" aria-hidden="true">
              %(zurueck)s
              <span class="schirm__titel">Ergebnis</span>
            </div>
            <div class="schirm__inhalt" aria-hidden="true">
              <span class="app-reise">
                <span class="app-reise__wort">Deine Reise:<b>28 km</b></span>
                <span class="app-reise__plan">%(plan)s</span>
              </span>
              <span class="app-ergebnis app-stufe" style="--i:0">
                <span class="app-ergebnis__wort">Dein PKW (Benzin)
                  <b class="app-wert"><span class="app-zahl"></span>&#8239;kg
                    CO<sub>2</sub></b></span>
                <span class="app-marke app-marke--warm">5,8&#8239;kg</span>
              </span>
              <p class="app-ueber">Klimafreundlichere Alternativen</p>
              <span class="app-liste">%(zeilen)s</span>
              <span class="app-gleich app-stufe" style="--i:4">
                <span class="app-gleich__wort">%(baum)s
                  <span>Emissionen ausgleichen
                    <em>Ein Baum f&uuml;r 4,4&#8239;kg CO<sub>2</sub></em></span></span>
                <span class="app-knopf app-knopf--klein">Jetzt ausgleichen</span>
              </span>
            </div>
          </div>
          <span class="geraet__strich" aria-hidden="true"></span>
        </div>'''


def schirme(alt1, alt2):
    """Beide Geraete als ein Stueck Markup."""
    eins = EINS % dict(
        alt=alt1, zurueck=zeichen('zurueck', 'app-zurueck'),
        auto=zeichen('auto'), zapf=zeichen('zapf'), kreis=zeichen('kreis'),
        pfeil=zeichen('pfeil'), ziel=zeichen('ziel', 'app-ziel'),
        ort=zeichen('ort'), weiter=zeichen('weiter', 'app-weiter'),
        plan=PLAN, stift1=stift(1, 24, 74), stift2=stift(2, 68, 24))
    zeilen = '\n'.join([
        zeile(1, 'bus',  '&Ouml;PNV / Bus', '1,4', '&minus;76&#8239;%',
              '&minus;76&#8239;%', 'Ersparnis: 4,4&#8239;kg'),
        zeile(2, 'bahn', 'Bahn / Zug', '0,8', '&minus;86&#8239;%', '&minus;86&#8239;%'),
        zeile(3, 'rad',  'Fahrrad / E-Bike', '0,0', '&minus;100&#8239;%', '0&#8239;g'),
    ])
    zwei = ZWEI % dict(alt=alt2, zurueck=zeichen('zurueck', 'app-zurueck'),
                       plan=PLAN, zeilen=zeilen, baum=zeichen('baum'))
    return eins + '\n        ' + zwei
