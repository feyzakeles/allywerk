# -*- coding: utf-8 -*-
import io, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nav import block
from dienste import (DIENSTE, KURZCHECK, BESCHREIBUNG, WEBDESIGN,
                     WEBDESIGN_EINLEITUNG, BARRIERE, BARRIERE_EINLEITUNG,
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

OBEN = """  <div class="nach-oben">
    <a href="#seitenanfang">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg>
      <span>Nach oben</span>
    </a>
  </div>"""

def schluss(pre):
    return '''  <section class="schluss" aria-labelledby="t-schluss">
    <div class="bahn">
      <div class="schluss__tafel">
        <h2 id="t-schluss">Reden wir &uuml;ber Ihre Website</h2>
        <p>Schicken Sie uns die Adresse und was Sie besch&auml;ftigt. Wir sehen kurz nach und melden uns mit einer ehrlichen Einsch&auml;tzung &ndash; auch dann, wenn eine Pr&uuml;fung bei Ihnen gerade nichts bringt.</p>
        <p class="knopfzeile knopfzeile--mitte">
          <a class="knopf knopf--voll" href="%(pre)skontakt/">Kontakt aufnehmen</a>
          <a class="knopf knopf--hell" href="%(pre)sbarrierefreiheit/#kurzcheck">Kurzcheck starten</a>
        </p>
      </div>
    </div>
  </section>''' % dict(pre=pre)

# Der Fuss als Tafel, nach einem Entwurf, den Feyza am 22.12.2026
# mitgebracht hat (dribbble.com/shots/27224601): links das Emblem mit
# einem Satz, in der Mitte zwei Spalten, rechts der Aufruf. Darunter
# ein Strich und die Rechtszeile.
#
# Das Emblem ist der .lm-Pfad aus img/logo.svg, also genau dieselbe
# Form wie im Kopf - nur ohne den Schriftzug daneben. Eigener viewBox
# (130 116 325 168, gemessen ueber getBBox), weil der des ganzen Logos
# auch den Schriftzug umfasst und das Emblem darin winzig stuende.
#
# Kein Anmeldefeld fuer einen Rundbrief. Im Entwurf steht dort eines;
# Allywerk verschickt keinen, und ein Feld, das nichts tut, ist
# schlimmer als keines. An seiner Stelle steht, was es wirklich gibt:
# der Weg zum Kontakt und die Adresse zum Hineinschreiben.
EMBLEM = ('<svg class="emblem" viewBox="130 116 325 168" aria-hidden="true" '
          'focusable="false" xmlns="http://www.w3.org/2000/svg">'
          '<path d="M138.51,152.42c-4.85-12.43,33.41-28.76,40.58-30.85,14.16-4.14,29.84-4.16,43.31,1.88,21.78,9.76,34.09,33.11,41.19,55.9,7.1,22.79,10.82,47.04,22.89,67.63.64,1.09,1.48,2.29,2.75,2.4,1.79.16,2.87-1.88,3.44-3.58,10.47-31.04,15.41-64.49,32.55-92.4,2.76-4.49,7.65-9.38,12.46-7.23,1.89.85,3.17,2.63,4.29,4.37,17.55,27.31,18.22,62.69,34.89,90.54,1.22,2.03,2.8,4.21,5.15,4.52,3.24.44,5.65-2.83,7.15-5.73,17.16-33.19,17.23-73.19,34.4-106.38,2.56-4.94,5.66-9.88,10.43-12.76,4.77-2.87,11.58-3.02,15.4,1.03,4.82,5.12,2.64,13.37.18,19.96-14.57,38.93-29.14,77.85-43.71,116.78-3.2,8.56-7.6,18.24-16.45,20.52-8.16,2.1-16.42-3.3-21.94-9.67-18.62-21.5-18.47-53.02-28.69-79.56-.58-1.49-1.41-3.18-2.99-3.49-2.04-.41-3.62,1.73-4.53,3.6-6.85,14.15-9,30.03-12.84,45.28-3.83,15.25-9.98,30.85-22.37,40.53-5.21,4.06-12.3,6.94-18.36,4.32-4.1-1.78-6.83-5.69-9-9.59-11.21-20.13-13.08-43.96-19.73-66.01-1.09-3.61-2.42-7.35-5.26-9.82-5.73-5-13.87-2.58-20.38-.84-10.39,2.78-20.86,4.15-31.39,6.12-9.17,1.72-18.45,4.61-25.49,10.74-7.03,6.13-11.32,16.13-8.55,25.03,2.75,8.83,11.47,14.45,20.21,17.5,10.83,3.78,23.63,4.49,33.08-1.99,7.15-4.9,11.26-13.06,17.14-19.44,1.2-1.3,2.54-2.57,4.23-3.06,4.72-1.39,8.84,3.77,10.03,8.54,2.87,11.54-2.5,24.11-11.5,31.88-9,7.77-21.04,11.27-32.91,12.08-18.62,1.27-38.25-4.12-51.47-17.29s-18.54-34.7-10.2-51.39c7.57-15.14,24.16-23.64,40.53-27.91,16.37-4.27,33.54-5.35,49.55-10.83,2.22-.76,4.51-1.66,6.07-3.41,3.7-4.14,1.73-10.79-1.49-15.31-6.6-9.27-17.6-15.05-28.94-16.08-11.34-1.02-22.88,2.51-32.23,9-4.27,2.97-8.16,6.56-12.86,8.8-4.7,2.24-10.61,2.89-14.89-.06-1.95-1.35-3.15-2.78-3.74-4.27Z"/></svg>')


def fuss(pre):
    return '''<footer>
  <div class="bahn">
    <div class="fusstafel">
      <div class="fusstafel__bogen" aria-hidden="true"></div>

      <div class="fuss-raster">
        <div class="fuss-marke">
          <a class="fuss-marke__ruf" href="%(p)s">
            %(emblem)s
            <span>Allywerk</span>
          </a>
          <p class="fuss-marke__satz">Websites, die erreichbar sind &ndash; f&uuml;r alle.
            Pr&uuml;fen, beheben, nachpr&uuml;fen nach WCAG 2.2 AA und BFSG. Aus K&ouml;ln.</p>
        </div>

        <nav class="fuss-spalte" aria-labelledby="f-seite">
          <h2 id="f-seite">Seite</h2>
          <ul>
            <li><a href="%(p)sueber/">&Uuml;ber uns</a></li>
            <li><a href="%(p)s#expertise">Leistungen</a></li>
            <li><a href="%(p)sbarrierefreiheit/#kurzcheck">Kurzcheck</a></li>
            <li><a href="%(p)skontakt/">Kontakt</a></li>
          </ul>
        </nav>

        <nav class="fuss-spalte" aria-labelledby="f-leistungen">
          <h2 id="f-leistungen">Leistungen</h2>
          <ul>
            <li><a href="%(p)sbarrierefreiheit/">Barrierefreiheit</a></li>
            <li><a href="%(p)swebdesign/">Webdesign</a></li>
            <li><a href="%(p)sseo/">SEO</a></li>
            <li><a href="%(p)ssocial-media/">Social Media</a></li>
            <li><a href="%(p)ski-automatisierung/">KI &amp; Automatisierung</a></li>
          </ul>
        </nav>

        <div class="fuss-ruf" aria-labelledby="f-ruf">
          <h2 id="f-ruf">Kurz nachfragen</h2>
          <p>Schicken Sie uns die Adresse Ihrer Website. Wir sehen nach
             und melden uns mit einer ehrlichen Einsch&auml;tzung.</p>
          <p class="fuss-ruf__zeile">
            <a class="knopf knopf--voll" href="%(p)skontakt/">Kontakt aufnehmen</a>
          </p>
          <p class="fuss-ruf__mail"><a href="mailto:info@allywerk.de">info@allywerk.de</a></p>
        </div>
      </div>

      <p class="fuss-hinweis">Diese Seite ist weder Rechts- noch Steuerberatung.
        F&uuml;r verbindliche Ausk&uuml;nfte wenden Sie sich an eine Anwaltskanzlei
        oder eine Steuerberatung.</p>

      <div class="fuss-boden">
        <nav class="fussnav" aria-label="Rechtliches">
          <a href="%(p)s">Startseite</a>
          <a href="%(p)simpressum.html">Impressum</a>
          <a href="%(p)sdatenschutz.html">Datenschutzerkl&auml;rung</a>
          <button type="button" id="statistik-aendern" hidden>Statistik-Einstellung &auml;ndern</button>
        </nav>

        <p class="fuss-jahr">&copy; 2026 Allywerk, K&ouml;ln</p>

        <ul class="fuss-rund" aria-label="Allywerk anderswo">
          <li><a href="https://www.linkedin.com/company/allywerk">
            <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6.3 10v7.6M6.3 6.6v.1M10.5 17.6V10M10.5 13.4c0-2.1 1.2-3.3 2.8-3.3s2.8 1.2 2.8 3.3v4.2"/></svg>
            <span class="nur-sr">Allywerk bei LinkedIn</span></a></li>
          <li><a href="https://feyzakeles.github.io/portfolioseite/">
            <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4.5 8h15v10.5h-15zM9.2 8V6.6a1.4 1.4 0 0 1 1.4-1.4h2.8a1.4 1.4 0 0 1 1.4 1.4V8"/></svg>
            <span class="nur-sr">Portfolio von Feyza Keles</span></a></li>
          <li><a href="mailto:info@allywerk.de">
            <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4.5 7h15v10h-15zM4.5 7.6l7.5 5.2 7.5-5.2"/></svg>
            <span class="nur-sr">E-Mail an info@allywerk.de</span></a></li>
        </ul>
      </div>
    </div>
  </div>
</footer>''' % dict(p=pre, emblem=EMBLEM)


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


KARTE_V = '''        <li class="lkarte">
          <span class="lkarte__zahl" aria-hidden="true">%(nr)02d</span>
          <h3 class="lkarte__titel">%(k)s</h3>
          <p class="lkarte__text">%(v)s</p>
        </li>'''

BIETEN_V = '''  <section class="abschnitt abschnitt--tint" id="bieten" aria-labelledby="t-bieten">
    <div class="bahn">
      <div class="kopfzeile">
        <span class="augenbraue">Was wir bieten</span>
        <h2 id="t-bieten">Was dazugeh&ouml;rt</h2>
        <p>%(ein)s</p>
      </div>

      <ol class="leistungsraster">
%(karten)s
      </ol>
    </div>
  </section>'''


def bieten(einleitung, punkte):
    """Die Punkte der Seite als Karten. Die Ziffer traegt aria-hidden -
       die Liste zaehlt schon, und "01 Erst die Frage" vorgelesen waere
       nur Laerm."""
    karten = '\n'.join(KARTE_V % dict(nr=i + 1, k=k, v=v)
                       for i, (k, v) in enumerate(punkte))
    return BIETEN_V % dict(ein=einleitung, karten=karten)


HALT_V = '''        <li class="halt">
          <span class="halt__zahl" aria-hidden="true">%(nr)02d</span>
          <h3 class="halt__titel">%(k)s</h3>
          <p class="halt__text">%(v)s</p>
        </li>'''

PROZESS_V = '''  <section class="abschnitt" id="prozess" aria-labelledby="t-prozess">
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
      <div class="kopfzeile">
        <span class="augenbraue">Fragen</span>
        <h2 id="t-fragen">H&auml;ufige Fragen</h2>
        <p>Steht Ihre Frage nicht dabei? Schreiben Sie uns &ndash; wir antworten auch dann,
           wenn am Ende kein Auftrag daraus wird.</p>
      </div>

      <div class="fragen fragen--breit">
%(fragen)s
      </div>
    </div>
  </section>'''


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
<meta property="og:image:alt" content="Allywerk. Erreichbar für alle, und auffindbar. Zugänglichkeit und Auffindbarkeit, Köln. Geprüft nach BFSG, EN 301 549 und WCAG 2.2 AA.">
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

%(schluss)s

%(oben)s

</main>

%(fuss)s

<script src="%(p)sjs/navigation.js" defer></script>
<script src="%(p)sjs/auftritt.js" defer></script>
<script src="%(p)sjs/statistik.js" defer></script>
%(extra)s</body>
</html>
''' % dict(titel=titel, besch=besch, ordner=ordner, p=pre, banner=banner,
           kopf=kopf(pre), inhalt=inhalt, schluss=schluss(pre), fuss=fuss(pre),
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
    lis = "\n".join('        <li><strong>%s</strong> %s</li>' % (k, v) for k, v in punkte)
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
    rumpf = WD_BAUSTEINE.get(
        anker, '      <ul class="grenzen">\n%s\n      </ul>' % lis)
    return (
        '  <section class="abschnitt%s" id="%s" aria-labelledby="t2-%s">\n'
        '    <div class="bahn">\n'
        '%s\n'
        '%s%s\n'
        '    </div>\n'
        '  </section>' % (' abschnitt--tint' if i % 2 else '', anker, anker,
                          kopf, rumpf, cta))


def lange_seite(ordner, h1, augenbraue, seiten_ein, tabelle, titel_tag,
                knopf=None, skripte=()):
    """Derselbe Aufbau wie bei den acht einfachen Seiten: Kopf, dann der
       eigene Inhalt, dann Prozess und Fragen."""
    teile = [dienstkopf(augenbraue, h1, seiten_ein, knopf, ordner=ordner)]
    teile += [lang_abschnitt(i, *a) for i, a in enumerate(tabelle)]
    teile.append(prozess(ordner))
    f = seitenfragen(ordner)
    if f:
        teile.append(f)
    seite(ordner, titel_tag, BESCHREIBUNG[ordner], "\n\n".join(teile),
          skripte=skripte + (('fragen.js',) if f else ()))
    print('gebaut: /%s/ mit %d Abschnitten' % (ordner, len(teile)))


lange_seite('webdesign', 'Webdesign', 'Web &amp; App', WEBDESIGN_EINLEITUNG,
            WEBDESIGN, 'Webdesign – Allywerk, Köln', knopf='Projekt besprechen')
# Diese eine Seite traegt das Kurzcheck-Werkzeug und braucht deshalb
# als einzige js/kurzcheck.js.
lange_seite('barrierefreiheit', 'Barrierefreiheit', 'Pr&uuml;fen und beheben',
            BARRIERE_EINLEITUNG, BARRIERE, 'Barrierefreiheit – Allywerk, Köln',
            knopf='Pr&uuml;fung anfragen', skripte=('kurzcheck.js',))
