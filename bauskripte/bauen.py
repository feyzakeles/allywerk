# -*- coding: utf-8 -*-
import io, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nav import block
from dienste import (DIENSTE, KURZCHECK, BESCHREIBUNG, WEBDESIGN,
                     WEBDESIGN_EINLEITUNG, BARRIERE, BARRIERE_EINLEITUNG,
                     BARRIERE_RASTER,
                     BAUSTEINE, WD_BAUSTEINE,
                     FAMILIE, PROZESS, PROZESS_KOPF, FRAGEN_SEITE)

# Kopf und Einwilligungsbanner stammen aus einer von Hand gepflegten
# Seite in einem Ordner – dort zeigt jeder Verweis zur Wurzel mit '../'.
# Bis zum 18.12.2026 war das /check/; seit der Kurzcheck nach
# /barrierefreiheit/#kurzcheck umgezogen ist, steht dort nur noch eine
# Weiterleitung ohne Kopf. Jetzt liefert /kontakt/ die Vorlage.
vorlage = io.open('kontakt/index.html', encoding='utf-8').read()
kopf_vorlage = re.search(r'<header class="kopf">.*?</header>', vorlage, re.S).group(0)
banner = re.search(r'<div class="statistik" id="statistik-banner".*?\n</div>', vorlage, re.S).group(0)
muster_nav = re.compile(r'  <div class="menue" id="menue".*?\n  </div>', re.S)

def kopf(pre):
    """Kopf fuer eine Seite in der Tiefe `pre`. Die Vorlage stammt aus
       /kontakt/, dort zeigt jeder Verweis zur Wurzel mit '../'. Erst die
       Praefixe tauschen, dann das Menue einsetzen - umgekehrt wuerde der
       frisch gebaute Block gleich wieder umgeschrieben."""
    t = kopf_vorlage
    # Die Marke selbst: auf der Startseite waere href="" sinnlos, dort
    # springt sie an den Anfang (dasselbe Ziel wie "Nach oben").
    t = t.replace('href="../"', 'href="%s"' % (pre if pre else '#seitenanfang'))
    t = t.replace('href="../', 'href="%s' % pre)
    return muster_nav.sub(lambda m: block(pre), t, count=1)

THEMA = ("<!-- Das gewählte Thema steht vor dem ersten Bild fest. Läuft es erst\n"
         "     unten mit navigation.js, blitzt bei jedem Seitenwechsel kurz das\n"
         "     falsche auf. Vier Zeilen, kein Netzverkehr, kein Cookie. -->\n"
         "<script>(function(){try{var t=localStorage.getItem('allywerk-thema');\n"
         "if(t==='hell'||t==='dunkel')document.documentElement."
         "setAttribute('data-theme',t==='hell'?'light':'dark');}catch(e){}})();</script>\n")

muster_kopf = re.compile(r'<header class="kopf">.*?</header>', re.S)

def kopf_ersetzen(s, pre):
    """Tauscht in einer fertigen Seite den ganzen Kopf gegen die Vorlage
       und setzt den Thema-Schnipsel in den <head>, falls er fehlt."""
    s = muster_kopf.sub(lambda m: kopf(pre), s, count=1)
    # Nicht ueber das Praefix suchen: Impressum und Datenschutz schreiben
    # "css/stil.css", die uebrigen "../css/stil.css" oder "./css/...".
    m = re.search(r'<link rel="stylesheet" href="[^"]*css/stil\.css">\n', s)
    if 'allywerk-thema' not in s and m:
        s = s[:m.end()] + THEMA + s[m.end():]
    return s

# Der Nach-oben-Knopf, schwebend unten rechts. Er stand am 22.12.2026
# kurz zusammen mit LinkedIn in einer Gruppe; LinkedIn gehoert aber in
# die unterste Zeile des Fusses, gleich neben ihn - so wie im
# Referenzbild (agentur-pacemaker.de). Die Gruppe bleibt trotzdem: Sie
# traegt die Lage, und ein zweiter Knopf koennte spaeter dazukommen,
# ohne dass wieder alles umgebaut werden muss.
OBEN = """  <div class="schwebe">
    <div class="nach-oben">
      <a href="#seitenanfang">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg>
        <span>Nach oben</span>
      </a>
    </div>
  </div>"""

# Die Kontakttafel "Reden wir ueber Ihre Website" stand bis zum
# 22.12.2026 zwischen dem letzten Abschnitt und dem Fuss. Sie fiel weg,
# weil der Fuss damals selbst zum Kurzcheck aufrief und zwei Aufrufe
# direkt untereinander einer zu viel sind. bauen2.py nimmt sie auch aus
# den Seiten heraus, die nicht neu gebaut werden.
#
# Seit dem Umbau des Fusses am 22./23.12.2026 ruft der Fuss zu nichts
# mehr auf - er traegt Klaim, drei Spalten und die Rechtsverweise. Die
# Leistungsseiten endeten damit ohne jeden naechsten Schritt. Deshalb
# steht seit dem 23.12.2026 hinter den Fragen wieder ein Schluss, siehe
# schluss() weiter unten. Ein Aufruf, nicht zwei.


# Der Fuss, nach einer Vorlage von Feyza vom 22.12.2026: ueber die
# ganze Breite, zwei weiche Verlaeufe ueber dem Fliederton, links das
# App-Symbol mit einem Satz, dann zwei Spalten, rechts der Kurzcheck.
# Darunter ein Strich, Jahr und Rechtsverweise.
#
# Das Symbol ist img/favicon.svg - dasselbe, das im Browsertab steht,
# als <img> und nicht inline: Es traegt seine eigenen Farben (weiss auf
# Violett) und soll in beiden Themen gleich aussehen. alt="" und
# aria-hidden, weil "Allywerk" gleich daneben steht.
#
# Alle Adressen entstehen wie ueberall aus dem Praefix zur Wurzel, nicht
# aus einem fuehrenden Schraegstrich: Dieselbe Seite muss sich auch
# oeffnen lassen, wenn sie nicht unter einem Wurzelverzeichnis liegt.


def fuss(pre):
    # Auf der Startseite waere href="" ein Verweis auf die Seite selbst,
    # samt Abfragezeichenfolge. Der Kopf macht es schon so: Dort springt
    # die Marke an den Anfang statt die Seite neu zu laden.
    wurzel = pre if pre else '#seitenanfang'
    return '''<footer class="fuss">
  <div class="fuss__innen">
    <div class="fuss__raster">
      <div class="fuss__marke">
        <a class="fuss__emblem-link" href="%(wurzel)s">
          <img class="fuss__emblem" src="%(p)simg/favicon.svg" alt="" width="44" height="44" aria-hidden="true">
          <strong>Allywerk</strong>
        </a>
        <p class="fuss__claim">
          Werbeagentur aus K&ouml;ln. Websites, Inhalte und Social Media &ndash; barrierefrei gebaut
          und gepr&uuml;ft nach WCAG 2.2 AA.
        </p>
      </div>

      <nav class="fuss__spalte" aria-labelledby="f-seite">
        <h2 id="f-seite">Seite</h2>
        <ul>
          <li><a href="%(p)sueber/">&Uuml;ber uns</a></li>
          <li><a href="%(p)s#expertise">Leistungen</a></li>
          <li><a href="%(p)sbarrierefreiheit/#kurzcheck">Kurzcheck</a></li>
          <li><a href="%(p)skontakt/">Kontakt</a></li>
        </ul>
      </nav>

      <nav class="fuss__spalte" aria-labelledby="f-leistungen">
        <h2 id="f-leistungen">Leistungen</h2>
        <ul>
          <li><a href="%(p)swebdesign/">Webdesign</a></li>
          <li><a href="%(p)sbarrierefreiheit/">Barrierefreiheit</a></li>
          <li><a href="%(p)sapp/">App-Entwicklung</a></li>
          <li><a href="%(p)ski-automatisierung/">KI &amp; Automatisierung</a></li>
          <li><a href="%(p)ssocial-media/">Social Media</a></li>
        </ul>
      </nav>

      <nav class="fuss__spalte" aria-labelledby="f-recht">
        <h2 id="f-recht">Rechtliches</h2>
        <ul>
          <li><a href="%(wurzel)s">Startseite</a></li>
          <li><a href="%(p)simpressum.html">Impressum</a></li>
          <li><a href="%(p)sdatenschutz.html">Datenschutzerkl&auml;rung</a></li>
        </ul>
        <!-- Steht ausserhalb der Liste: Der Knopf traegt hidden, bis
             js/statistik.js ihn zeigt. Als Listenpunkt bliebe solange
             ein leerer Punkt samt Abstand stehen. -->
        <button type="button" id="statistik-aendern" class="fuss__knopf" hidden>Statistik-Einstellung</button>
      </nav>
    </div>

    <div class="fuss__unten">
      <p class="fuss__hinweis">
        &copy; 2026 Allywerk <span aria-hidden="true">&middot;</span> K&ouml;ln
        <span aria-hidden="true">&middot;</span> Keine Rechts- oder Steuerberatung.
      </p>
      <p class="fuss__anderswo">
        <a href="https://www.linkedin.com/company/allywerk">
          <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6.3 10v7.6M6.3 6.6v.1M10.5 17.6V10M10.5 13.4c0-2.1 1.2-3.3 2.8-3.3s2.8 1.2 2.8 3.3v4.2"/></svg>
          <span>LinkedIn</span>
        </a>
      </p>
    </div>
  </div>
</footer>''' % dict(p=pre, wurzel=wurzel)


def entity_frei(t):
    for a,b in [('&amp;','&'),('&uuml;','ü'),('&Uuml;','Ü'),('&auml;','ä'),('&Auml;','Ä'),
                ('&ouml;','ö'),('&Ouml;','Ö'),('&szlig;','ß'),('&ndash;','–')]:
        t = t.replace(a,b)
    return t


# =================================================== Aufbau einer Leistungsseite
# Seit dem 22.12.2026 sind alle Leistungsseiten gleich aufgebaut, nach
# einem Vorbild, das Feyza mitgebracht hat (agentur-pacemaker.de):
#
#   1. Kopf      Brotkrumen, Augenbraue, grosse Ueberschrift, ein Satz,
#                zwei Knoepfe
#   2. Bieten    "Was dazugehoert": die Punkte der Seite als Karten
#   3. Prozess   "So gehen wir vor": die Schritte als waagerechte Spur
#   4. Fragen    drei je Seite, als Akkordeon
#
# Davor stand auf jeder Seite nur eine Ueberschrift und eine graue
# Tafel mit einer Liste. Der Inhalt ist derselbe geblieben: Was in der
# Tabelle unter `punkte` steht, sind jetzt die Karten; der Einzeiler
# aus dem Kachelraster ist der Satz unter der Ueberschrift, die
# Einleitung steht ueber den Karten. Neu geschrieben sind nur Prozess
# und Fragen.

KOPF_V = '''  <section class="abschnitt dienstkopf" aria-labelledby="%(anker)s">
    <div class="bahn">
      <p class="brotkrumen"><a href="../#expertise">Leistungen</a> <span aria-hidden="true">/</span> %(gruppe)s</p>
      <span class="augenbraue">%(gruppe)s</span>
      <h1 id="%(anker)s" class="dienstkopf__titel">%(titel)s</h1>
      <p class="dienstkopf__lead">%(lead)s</p>
      <p class="knopfzeile">
        <a class="knopf knopf--voll" href="../kontakt/">%(erst)s</a>
        <a class="knopf knopf--rand" href="%(check)s">Kurzcheck starten</a>
      </p>
    </div>
  </section>'''


def dienstkopf(gruppe, titel, lead, knopf, anker='t-d', ordner=None):
    """Der Kopf einer Leistungsseite. Die Ueberschrift steht allein und
       gross; der Einzeiler darunter ist derselbe, der im Kachelraster
       auf der Startseite steht - zweimal dasselbe Versprechen, nicht
       zwei verschiedene.

       Zweiter Knopf immer der Kurzcheck: Er kostet nichts, und wer auf
       einer Leistungsseite steht und noch nicht schreiben will, hat
       damit trotzdem einen naechsten Schritt."""
    # Auf /barrierefreiheit/ steht der Kurzcheck auf derselben Seite -
    # ein Verweis, der erst hinauf und dann wieder herunter zeigt, waere
    # derselbe Sprung mit einem Umweg.
    check = ('#kurzcheck' if ordner == 'barrierefreiheit'
             else '../barrierefreiheit/#kurzcheck')
    return KOPF_V % dict(gruppe=gruppe, titel=titel, lead=lead, check=check,
                         erst=knopf or 'Kontakt aufnehmen', anker=anker)


SATZ_V = '        <p><strong>%(k)s</strong> %(v)s</p>'

BIETEN_V = '''  <section class="abschnitt abschnitt--tint" id="bieten" aria-labelledby="t-bieten">
    <div class="bahn">
      <!-- Text links, Ueberschrift rechts - dasselbe Paar wie bei der
           Umsetzung auf /barrierefreiheit/. Bis zum 24.12.2026 standen
           hier vier nummerierte Karten; es waren nie vier gleichartige
           Dinge, sondern vier Saetze darueber, was dazugehoert. -->
      <div class="wortpaar">
        <div class="wortpaar__kopf">
          <span class="augenbraue">Was wir bieten</span>
          <h2 id="t-bieten">Was dazugeh&ouml;rt</h2>
        </div>
        <div class="wortpaar__text">
          <p>%(ein)s</p>
%(saetze)s
        </div>
      </div>
    </div>
  </section>'''


def bieten(einleitung, punkte):
    """Die Punkte der Seite als Flie&szlig;text, nicht als Karten. Der
       Stichpunkt bleibt als fettes Wort am Satzanfang stehen - er
       sagt, worum es geht, ohne dass ein Rahmen darum noetig waere."""
    saetze = '\n'.join(SATZ_V % dict(k=k, v=v) for k, v in punkte)
    return BIETEN_V % dict(ein=einleitung, saetze=saetze)


# ------------------------------------------------- "Was dazugehoert"
# als Raster. Sieben der zehn Leistungsseiten tragen den Abschnitt als
# Fliesstext (siehe bieten()); /cms/ und /webdesign/ sagen dasselbe in
# eigenen Abschnitten. /barrierefreiheit/ hatte ihn gar nicht - sie
# wird ueber lange_seite() gebaut, und dort gab es ihn nie.
#
# Hier steht er seit dem 24.12.2026 als Raster nach Feyzas Vorlage:
# sechs Felder, nur durch Haarlinien getrennt. Die Sinnbilder sind
# Schmuck und tragen aria-hidden - jedes Feld sagt im Titel selbst,
# worum es geht.
SINNBILD = {
 'blitz':    '<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8z"/>',
 'liste':    ('<rect x="8.5" y="2.5" width="7" height="4" rx="1.2"/>'
              '<path d="M15.5 4.5H18a2 2 0 0 1 2 2V20a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2'
              'V6.5a2 2 0 0 1 2-2h2.5"/>'
              '<path d="m9 14 2 2 4.2-4.4"/>'),
 'tastatur': ('<rect x="2" y="6" width="20" height="12" rx="2"/>'
              '<path d="M6.5 10h.01M10.2 10h.01M13.8 10h.01M17.5 10h.01M8 14h8"/>'),
 'bericht':  ('<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/>'
              '<path d="M14 3v5h5M9 13h6M9 17h4"/>'),
 # Ein Schraubenschluessel war als Strichzeichnung bei 24 px nicht zu
 # erkennen - der Bogen um das Maul wurde zum Klecks. Zwei Regler
 # sagen dasselbe und bleiben klar: an einem bestehenden System wird
 # geschraubt, nicht neu gebaut.
 'werkzeug': ('<path d="M4 7h9M17 7h3M4 17h3M11 17h9"/>'
              '<circle cx="15" cy="7" r="2"/><circle cx="9" cy="17" r="2"/>'),
 'haken':    '<circle cx="12" cy="12" r="9"/><path d="M8.3 12.2 11 14.9l4.8-5.4"/>',
}

RASTERFELD_V = '''        <article class="rasterfeld">
          <span class="rasterfeld__zeichen" aria-hidden="true">
            <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">%(ikon)s</svg>
          </span>
          <h3 class="rasterfeld__titel">%(k)s</h3>
          <p class="rasterfeld__text">%(v)s</p>
        </article>'''

RASTER_V = '''  <section class="abschnitt abschnitt--tint" id="bieten" aria-labelledby="t-bieten">
    <div class="bahn">
      <div class="kopfzeile">
        <span class="augenbraue">Was wir bieten</span>
        <h2 id="t-bieten">Was dazugeh&ouml;rt</h2>
        <p>%(ein)s</p>
      </div>

      <div class="raster">
%(felder)s
      </div>
    </div>
  </section>'''


def raster(einleitung, felder):
    """Sechs Felder in einem Raster. Drei Spalten ab 56 rem, zwei ab
       44 rem, darunter eines - sechs geht in allen dreien glatt auf,
       es bleibt nie ein einzelnes Feld allein in der letzten Zeile.

       Die Linien entstehen nicht aus Raendern an den Feldern, sondern
       aus einer Luecke von 1 px, durch die der Grund des Rasters
       durchscheint. So trifft jede Linie genau einmal, egal wie viele
       Spalten die Breite gerade hergibt."""
    k = '\n'.join(RASTERFELD_V % dict(ikon=SINNBILD[i], k=t, v=v)
                  for i, t, v in felder)
    return RASTER_V % dict(ein=einleitung, felder=k)


# Titel und Text in einer gemeinsamen Huelle: Ab 56 rem liegen die
# Halte abwechselnd ueber und unter der Linie, und die beiden muessen
# dabei zusammenbleiben. Darunter aendert die Huelle nichts.
#
# Ein <div>, kein <span>: Eine <h3> ist Flussinhalt und darf in einem
# <span> gar nicht stehen.
HALT_V = '''            <li class="halt">
              <span class="halt__zahl" aria-hidden="true">%(nr)02d</span>
              <div class="halt__wort">
                <h3 class="halt__titel">%(k)s</h3>
                <p class="halt__text">%(v)s</p>
              </div>
            </li>'''

# Die Buehne um die Spur. Ohne js/weg.js sind .wegbuehne und
# .wegbuehne__fenster zwei gewoehnliche Kaesten ohne eigene Masse, und
# die Spur steht darin wie bisher - alle Halte sichtbar, Linie voll.
PROZESS_V = '''  <section class="abschnitt" id="prozess" aria-labelledby="t-prozess">
    <div class="wegbuehne wegbuehne--%(n)d">
      <div class="wegbuehne__fenster">
        <div class="bahn">
          <div class="kopfzeile">
            <span class="augenbraue">Unser Prozess</span>
            <h2 id="t-prozess">%(titel)s</h2>
            <p>%(unter)s</p>
          </div>

          <ol class="spurweg spurweg--%(n)d">
%(halte)s
          </ol>
        </div>
      </div>
    </div>
  </section>'''


def prozess(ordner):
    """Die Schritte als waagerechte Spur. Drei Ablaeufe fuer zehn Seiten
       - siehe FAMILIE in dienste.py. Was wir bauen, was wir pruefen und
       was wir in Gang bringen, laeuft jeweils gleich ab; zehn erfundene
       Ablaeufe waeren nur zehnmal dieselbe Erzaehlung."""
    art = FAMILIE.get(ordner, 'bauen')
    titel, unter = PROZESS_KOPF[art]
    halte = '\n'.join(HALT_V % dict(nr=i + 1, k=k, v=v)
                      for i, (k, v) in enumerate(PROZESS[art]))
    return PROZESS_V % dict(titel=titel, unter=unter, halte=halte,
                            n=len(PROZESS[art]))


FRAGE_V = '''        <div class="frage">
          <h3 class="frage__kopf" id="f-s%(n)d">%(f)s</h3>
          <div class="frage__fach" id="a-s%(n)d">
            <div class="frage__inhalt">
%(a)s
            </div>
          </div>
        </div>'''

FRAGEN_V = '''  <section class="abschnitt abschnitt--tint" id="fragen" aria-labelledby="t-fragen">
    <div class="bahn">
      <div class="kopfzeile kopfzeile--mitte">
        <span class="augenbraue">FAQ</span>
        <h2 id="t-fragen">H&auml;ufige Fragen</h2>
        <p>Steht Ihre Frage nicht dabei? Schreiben Sie uns &ndash; wir antworten auch dann,
           wenn am Ende kein Auftrag daraus wird.</p>
      </div>

      <div class="fragen fragen--breit">
%(fragen)s
      </div>
    </div>
  </section>'''


SCHLUSS_V = '''  <section class="abschnitt schluss" aria-labelledby="t-schluss">
    <div class="bahn">
      <div class="kopfzeile kopfzeile--mitte">
        <span class="augenbraue">Kontakt</span>
        <h2 id="t-schluss">Reden wir &uuml;ber Ihr Vorhaben</h2>
        <p>Erz&auml;hlen Sie kurz, worum es geht. Sie bekommen eine ehrliche
           Einsch&auml;tzung: was zu tun ist, was es kostet und ob sich der
           Aufwand lohnt.</p>
      </div>
      <p class="knopfzeile knopfzeile--mitte">
        <a class="knopf knopf--voll" href="../kontakt/">Kontakt aufnehmen</a>
        <a class="knopf knopf--rand" href="%(check)s">Kurzcheck starten</a>
      </p>
    </div>
  </section>'''


def schluss(ordner):
    """Der letzte Abschnitt jeder Leistungsseite: ein Aufruf, nachdem die
       Fragen beantwortet sind. Seit die Anfrage-Knoepfe unter den
       einzelnen Abschnitten weg sind, ist das der einzige Ort auf der
       Seite, an dem jemand Kontakt aufnimmt - der Fuss ruft zu nichts
       mehr auf."""
    check = ('#kurzcheck' if ordner == 'barrierefreiheit'
             else '../barrierefreiheit/#kurzcheck')
    return SCHLUSS_V % dict(check=check)


def seitenfragen(ordner):
    """Drei Fragen je Seite, dasselbe Akkordeon wie auf der Startseite.
       Ohne js/fragen.js steht jede Antwort offen da - deshalb steht im
       HTML kein <button>, sondern nur eine Ueberschrift und ein Text."""
    paare = FRAGEN_SEITE.get(ordner)
    if not paare:
        return ''
    block = []
    for i, (f, a) in enumerate(paare, 1):
        zeilen = '\n'.join('              ' + t + '</p>'
                           for t in a.split('</p>') if t.strip())
        block.append(FRAGE_V % dict(n=i, f=f, a=zeilen))
    return FRAGEN_V % dict(fragen='\n'.join(block))


def seite(ordner, titel, besch, inhalt, pre='../', skripte=()):
    s = '''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(titel)s</title>
<meta name="description" content="%(besch)s">
<link rel="icon" href="%(p)simg/favicon.svg">
<link rel="canonical" href="https://allywerk.de/%(ordner)s/">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="Allywerk">
<meta property="og:url" content="https://allywerk.de/%(ordner)s/">
<meta property="og:title" content="%(titel)s">
<meta property="og:description" content="%(besch)s">
<meta property="og:image" content="https://allywerk.de/img/vorschaubild.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Allywerk. Werbung, die ankommt. Bei allen. Werbeagentur · Barrierefreiheit · Köln. allywerk.de, geprüft nach BFSG, EN 301 549 und WCAG 2.2 AA.">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="%(p)scss/stil.css">
<!-- Das gewählte Thema steht vor dem ersten Bild fest. Läuft es erst
     unten mit navigation.js, blitzt bei jedem Seitenwechsel kurz das
     falsche auf. Vier Zeilen, kein Netzverkehr, kein Cookie. -->
<script>(function(){try{var t=localStorage.getItem('allywerk-thema');
if(t==='hell'||t==='dunkel')document.documentElement.setAttribute('data-theme',t==='hell'?'light':'dark');}catch(e){}})();</script>
<!-- Kein Tracking-Schnipsel hier einfügen. Der Tag Manager läuft über
     js/statistik.js und wird erst nach Einwilligung geladen (§ 25 TDDDG). -->
</head>
<body>
<a class="springen" href="#inhalt">Zum Inhalt springen</a>

%(banner)s

<div id="seitenanfang" tabindex="-1"></div>

%(kopf)s

<main id="inhalt">

%(inhalt)s

%(oben)s

</main>

%(fuss)s

<script src="%(p)sjs/navigation.js" defer></script>
<script src="%(p)sjs/auftritt.js" defer></script>
<script src="%(p)sjs/weg.js" defer></script>
<script src="%(p)sjs/statistik.js" defer></script>
%(extra)s</body>
</html>
''' % dict(titel=titel, besch=besch, ordner=ordner, p=pre, banner=banner,
           kopf=kopf(pre), inhalt=inhalt, fuss=fuss(pre),
           oben=OBEN,
           extra=''.join('<script src="%sjs/%s" defer></script>\n' % (pre, d)
                         for d in skripte))
    if not os.path.isdir(ordner):
        os.makedirs(ordner)
    io.open(ordner + '/index.html', 'w', encoding='utf-8').write(s)
    return s

# ------------------------------------------------- die acht Leistungsseiten
# Vier Abschnitte je Seite, immer in derselben Reihenfolge: Kopf,
# Karten, Prozess, Fragen. Seiten mit einem eigenen Baustein (BAUSTEINE)
# setzen diesen an die Stelle der Karten.
for ordner, gruppe, titel, kurz, pille, einleitung, punkte, knopf in DIENSTE:
    teile = [dienstkopf(gruppe, titel, kurz, knopf, ordner=ordner)]
    if ordner in BAUSTEINE:
        # /cms/ bringt zwei eigene Abschnitte mit ("Zwei Wege" und "Was
        # Sie in jedem Fall bekommen"), die dasselbe sagen wie die
        # Karten - nur ausfuehrlicher. Die Karten fallen dort deshalb
        # weg, und mit ihnen die Ueberschrift "Was dazugehoert": Eine
        # Ueberschrift, unter der nichts steht, ist schlimmer als keine.
        #
        # Der Baustein stammt aus der Zeit, als er als Rumpf *in* einen
        # offenen Abschnitt gesetzt wurde - er beginnt deshalb damit,
        # diesen zu schliessen. Hier steht er fuer sich, also muss der
        # Anfang weg. Die Zusicherung faengt es ab, falls jemand den
        # Baustein spaeter umschreibt.
        kopf_zu = '    </div>\n  </section>\n\n'
        roh = BAUSTEINE[ordner]
        assert roh.startswith(kopf_zu), \
            'BAUSTEINE[%r] faengt nicht mehr mit dem Schliesser an' % ordner
        teile.append(roh[len(kopf_zu):].rstrip() + '\n    </div>\n  </section>')
    else:
        teile.append(bieten(einleitung, punkte))
    teile.append(prozess(ordner))
    f = seitenfragen(ordner)
    if f:
        teile.append(f)
    teile.append(schluss(ordner))
    seite(ordner, '%s – Allywerk, Köln' % entity_frei(titel),
          BESCHREIBUNG[ordner], '\n\n'.join(teile),
          skripte=('fragen.js',) if f else ())
    print('gebaut: /%s/ mit %d Abschnitten' % (ordner, len(teile)))

# ------------------------------- Seiten mit mehreren Abschnitten
# /webdesign/ hat zwei eigene Abschnitte, /barrierefreiheit/ drei. Sie
# stehen zwischen den Karten und dem Prozess. Seit dem 22.12.2026
# traegt der Kopf die h1, nicht mehr der erste Abschnitt - jeder
# Abschnitt ist jetzt eine h2 mit Sprungmarke, auch der erste.
def lang_abschnitt(i, anker, titel, einleitung, punkte, knopf):
    lis = "\n".join('          <p><strong>%s</strong> %s</p>' % (k, v) for k, v in punkte)
    cta = ""
    if knopf:
        cta = ('\n      <p class="knopfzeile">\n        '
               '<a class="knopf knopf--voll" href="%s">%s</a>\n      </p>' % knopf)
    kopf = ('      <div class="kopfzeile kopfzeile--breit">\n'
            '        <div>\n'
            '          <h2 id="t2-%s">%s</h2>\n'
            '        </div>\n'
            '        <p>%s</p>\n'
            '      </div>' % (anker, titel, einleitung))
    # Ohne eigenen Baustein: Text links, Ueberschrift rechts, als
    # Absaetze statt als Liste im Rahmen.
    vorgabe = ('      <div class="wortpaar">\n'
               '        <div class="wortpaar__kopf">\n'
               '          <h2 id="t2-%s">%s</h2>\n'
               '        </div>\n'
               '        <div class="wortpaar__text">\n'
               '          <p>%s</p>\n%s\n'
               '        </div>\n'
               '      </div>' % (anker, titel, einleitung, lis))
    rumpf = WD_BAUSTEINE.get(anker, vorgabe)
    # Der Kurzcheck bringt seine eigene Ueberschrift mit, weil sie neben
    # dem Formular steht und nicht darueber. Zwei h2 mit derselben
    # Kennung waeren ein doppeltes id-Attribut - und aria-labelledby
    # zeigte auf die falsche.
    if 'id="t2-%s"' % anker in rumpf:
        kopf = None
    return (
        '  <section class="abschnitt%s" id="%s" aria-labelledby="t2-%s">\n'
        '    <div class="bahn">\n'
        '%s%s%s\n'
        '    </div>\n'
        '  </section>' % (' abschnitt--tint' if i % 2 else '', anker, anker,
                          kopf + '\n' if kopf else '', rumpf, cta))


def lange_seite(ordner, h1, augenbraue, seiten_ein, tabelle, titel_tag,
                knopf=None, skripte=(), mit_prozess=True, dazu=None):
    """Derselbe Aufbau wie bei den acht einfachen Seiten: Kopf, dann der
       eigene Inhalt, dann Prozess und Fragen.

       mit_prozess=False fuer /barrierefreiheit/: Die Seite erklaert
       ihren Ablauf schon im Kopf - Kurzcheck, Detail-Check, Umsetzung -
       und hat mit dem Bogen bereits eine klebende Buehne. Eine zweite
       mit fuenf Halten machte aus der Seite einen Gang."""
    teile = [dienstkopf(augenbraue, h1, seiten_ein, knopf, ordner=ordner)]
    # "Was dazugehoert" steht hier an derselben Stelle wie auf den
    # sieben Seiten, die ihn aus bieten() bekommen: gleich hinter dem
    # Kopf, vor den eigenen Abschnitten.
    if dazu:
        teile.append(raster(*dazu))
    teile += [lang_abschnitt(i, *a) for i, a in enumerate(tabelle)]
    if mit_prozess:
        teile.append(prozess(ordner))
    f = seitenfragen(ordner)
    if f:
        teile.append(f)
    teile.append(schluss(ordner))
    seite(ordner, titel_tag, BESCHREIBUNG[ordner], "\n\n".join(teile),
          skripte=skripte + (('fragen.js',) if f else ()))
    print('gebaut: /%s/ mit %d Abschnitten' % (ordner, len(teile)))


lange_seite('webdesign', 'Webdesign', 'Web &amp; App', WEBDESIGN_EINLEITUNG,
            WEBDESIGN, 'Webdesign – Allywerk, Köln', knopf='Projekt besprechen')
# Diese eine Seite traegt das Kurzcheck-Werkzeug und braucht deshalb
# als einzige js/kurzcheck.js.
lange_seite('barrierefreiheit', 'Barrierefreiheit', 'Pr&uuml;fen und beheben',
            BARRIERE_EINLEITUNG, BARRIERE, 'Barrierefreiheit – Allywerk, Köln',
            knopf='Pr&uuml;fung anfragen', skripte=('kurzcheck.js',),
            mit_prozess=False,
            dazu=('Was Sie bekommen, wenn Sie uns Ihre Website geben &ndash; von der '
                  'kostenlosen Stichprobe bis zur Nachpr&uuml;fung.', BARRIERE_RASTER))
