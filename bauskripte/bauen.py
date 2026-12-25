# -*- coding: utf-8 -*-
import io, json, re, os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nav import block
from dienste import (DIENSTE, KURZCHECK, BESCHREIBUNG, WEBDESIGN,
                     HALTUNG, KOPFTEXT, PROZESS_SEITE,
                     WEBDESIGN_EINLEITUNG, BARRIERE, BARRIERE_EINLEITUNG,
                     SINNBILDER, BILDER, BREITBILD, GABEL,
                     BILDBUEHNE,
                     WD_BAUSTEINE,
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

# Der Schnipsel, der im <head> vor dem ersten Bild laeuft. Was er tut und
# warum, steht im Kommentar darin - er geht genauso in jede Seite.
THEMA = u"""<!-- Zwei Dinge müssen vor dem ersten Bild feststehen, sonst blitzt beim
     Laden etwas Falsches auf.

     1. Das gewählte Thema. Liefe es erst unten mit navigation.js, sähe
        man bei jedem Seitenwechsel kurz das andere.

     2. Das Menü. Es steht im HTML als offene Liste, damit ohne
        JavaScript die ganze Navigation da ist; erst navigation.js macht
        daraus die Vollbildfläche und blendet sie aus. Das Skript lädt
        mit defer und läuft deshalb erst nach dem Parsen – bis dahin war
        die bildschirmhohe Liste kurz zu sehen. `js-menue-zu` schließt
        sie schon hier.

     Dazu gehört das Netz darunter: Käme navigation.js nicht an, bliebe
     das Menü ohne Knopf zum Öffnen unsichtbar. Darum nimmt der
     load-Zuhörer die Klasse wieder weg, falls navigation.js bis dahin
     nicht gelaufen ist (es setzt `js-menue`) – dann steht wieder die
     Liste da. Kein Netzverkehr, kein Cookie. -->
<script>(function(){var d=document.documentElement;
try{var t=localStorage.getItem('allywerk-thema');
if(t==='hell'||t==='dunkel')d.setAttribute('data-theme',t==='hell'?'light':'dark');}catch(e){}
d.classList.add('js-menue-zu');
addEventListener('load',function(){if(!d.classList.contains('js-menue'))d.classList.remove('js-menue-zu');});})();</script>
"""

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
      <nav class="brotkrumen" aria-label="Brotkrumen">
        <a href="../">Start</a><span aria-hidden="true">/</span><a href="../#expertise">Leistungen</a><span aria-hidden="true">/</span><span class="brotkrumen__hier" aria-current="page">%(krume)s</span>
      </nav>
      <span class="augenbraue">%(braue)s</span>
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
    # Die Brotkrume nennt die Seite selbst, nicht ihre Gruppe: Sie sagt,
    # wo man steht. Die Augenbraue traegt die Gruppe - oder, wo in
    # KOPFTEXT etwas steht, die Nummer der Kachel auf der Startseite.
    krume, braue = titel, KOPFTEXT.get(ordner, gruppe)
    return KOPF_V % dict(krume=krume, braue=braue, titel=titel, lead=lead,
                         check=check, erst=knopf or 'Kontakt aufnehmen',
                         anker=anker)




# ------------------------------------------------- "Was dazugehoert"
# als Raster. Sieben der zehn Leistungsseiten tragen den Abschnitt als
# Fliesstext (siehe bieten()); /webdesign/ sagt dasselbe in einem
# eigenen Abschnitt. /barrierefreiheit/ hatte ihn gar nicht - sie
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

 # Ab dem 24.12.2026 tragen alle acht Seiten mit "Was dazugehoert" das
 # Raster, nicht nur /barrierefreiheit/. Dafuer braucht jeder Punkt
 # sein Zeichen - welches, steht in SINNBILDER in dienste.py.
 'frage':    ('<circle cx="12" cy="12" r="9"/>'
              '<path d="M9.4 9.5a2.7 2.7 0 0 1 5.3.8c0 1.8-2.6 2.2-2.6 3.9"/>'
              '<path d="M12 17.5h.01"/>'),
 'stimme':   ('<path d="M4 9.5h3L11.5 6v12L7 14.5H4z"/>'
              '<path d="M15.2 9.3a4 4 0 0 1 0 5.4M18 6.6a8 8 0 0 1 0 10.8"/>'),
 'geraete':  ('<rect x="2.5" y="3.5" width="11.5" height="15" rx="2"/>'
              '<rect x="16.5" y="8" width="5" height="12.5" rx="1.5"/>'
              '<path d="M7 15.2h2.5M19 18h.01"/>'),
 'schluessel': ('<circle cx="8" cy="15.2" r="4.2"/>'
              '<path d="m11 12.2 9-9M17.4 5.6l2.2 2.2M14.9 8.1l2.2 2.2"/>'),
 'weg':      ('<circle cx="6" cy="19" r="2.8"/><circle cx="18" cy="5" r="2.8"/>'
              '<path d="M8.8 19h8.4a3.4 3.4 0 0 0 0-6.8H6.8a3.4 3.4 0 0 1 0-6.8h8.4"/>'),
 'stift':    ('<path d="M16.4 3.6a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>'
              '<path d="m14.4 5.6 3 3"/>'),
 'zeiger':   '<path d="m4 4 6.4 15.8 2.2-6.5 6.6-2.2z"/><path d="m13.2 13.2 5.4 5.4"/>',
 'schild':   ('<path d="M12 2.8 20 6v5.4c0 4.6-3.2 8.2-8 9.8-4.8-1.6-8-5.2-8-9.8V6z"/>'
              '<path d="m9 12 2.2 2.2L15.3 10"/>'),
 # Der Pfeil in die Klammer war das Zeichen fuers Anmelden, nicht
 # fuers Umziehen. Zwei Pfeile in beide Richtungen sagen klarer, dass
 # etwas von einem Ort zum anderen geht.
 'umzug':    ('<path d="M3.5 8.5h15M15.2 5.2l3.3 3.3-3.3 3.3"/>'
              '<path d="M20.5 15.5h-15M8.8 12.2 5.5 15.5l3.3 3.3"/>'),
 # Ein Zahnrad als Strichzeichnung wurde bei 24 px zur Sonne: Der
 # kleine Kreis mit acht abgesetzten Strichen hat keine Zaehne, nur
 # Strahlen. Fuer "Technik" sagen spitze Klammern dasselbe und sind
 # nicht zu verwechseln.
 'code':     '<path d="m8.4 16.6-4.6-4.6 4.6-4.6M15.6 7.4 20.2 12l-4.6 4.6"/>',
 'uhr':      '<circle cx="12" cy="12" r="9"/><path d="M12 6.6V12l3.6 2.2"/>',
 'ort':      ('<path d="M12 21.4c0 0 7-5.7 7-11a7 7 0 1 0-14 0c0 5.3 7 11 7 11z"/>'
              '<circle cx="12" cy="10.2" r="2.6"/>'),
 'sprechblase': ('<path d="M20.4 11.5a7.5 7.5 0 0 1-8.1 7.5 8.6 8.6 0 0 1-2.6-.4L4.6 20.4'
              'l1.7-4.9a7.3 7.3 0 0 1-.7-3.2A7.5 7.5 0 0 1 12.9 4.4a7.5 7.5 0 0 1 7.5 7.1z"/>'),
 'untertitel': ('<rect x="2.5" y="5" width="19" height="14" rx="2.5"/>'
              '<path d="M9.6 10.6a2.6 2.6 0 1 0 0 2.8M17.6 10.6a2.6 2.6 0 1 0 0 2.8"/>'),
 'kalender': ('<rect x="3" y="5.2" width="18" height="15.8" rx="2.3"/>'
              '<path d="M8 3v4.2M16 3v4.2M3 10.4h18"/>'),
 'kette':    ('<path d="M10.2 13.4a4.4 4.4 0 0 0 6.6.5l2.3-2.3a4.4 4.4 0 0 0-6.2-6.2l-1.4 1.3"/>'
              '<path d="M13.8 10.6a4.4 4.4 0 0 0-6.6-.5l-2.3 2.3a4.4 4.4 0 0 0 6.2 6.2l1.3-1.3"/>'),
 'absatz':   '<path d="M4 5.5h16M4 10h16M4 14.5h16M4 19h9"/>',
 'bild':     ('<rect x="3" y="3" width="18" height="18" rx="2.4"/>'
              '<circle cx="8.8" cy="9" r="1.8"/>'
              '<path d="m21 15.3-3.1-3.1a2 2 0 0 0-2.8 0L6.2 21"/>'),
 'kreislauf': ('<path d="M20.5 12a8.5 8.5 0 0 0-8.5-8.5 9.2 9.2 0 0 0-6.3 2.6L3.5 8.2"/>'
              '<path d="M3.5 3.6v4.6h4.6"/>'
              '<path d="M3.5 12a8.5 8.5 0 0 0 8.5 8.5 9.2 9.2 0 0 0 6.3-2.6l2.2-2.1"/>'
              '<path d="M20.5 20.4v-4.6h-4.6"/>'),
 'verboten': '<circle cx="12" cy="12" r="9"/><path d="m5.7 5.7 12.6 12.6"/>',
 'lupe':     '<circle cx="11" cy="11" r="7"/><path d="m16.3 16.3 4.2 4.2"/>',
 'server':   ('<rect x="3" y="3.8" width="18" height="7" rx="2.2"/>'
              '<rect x="3" y="13.2" width="18" height="7" rx="2.2"/>'
              '<path d="M7 7.3h.01M7 16.7h.01"/>'),
}

RASTERFELD_V = '''        <article class="rasterfeld">
          <span class="rasterfeld__zeichen" aria-hidden="true">
            <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">%(ikon)s</svg>
          </span>
          <h3 class="rasterfeld__titel">%(k)s</h3>
          <p class="rasterfeld__text">%(v)s</p>
        </article>'''

RASTERGITTER_V = '''      <div class="raster raster--%(n)d">
%(felder)s
      </div>'''

RASTER_V = '''  <section class="abschnitt abschnitt--tint" id="bieten" aria-labelledby="t-bieten">
    <div class="bahn">
      <div class="kopfzeile">
        <span class="augenbraue">Was wir bieten</span>
        <h2 id="t-bieten">Was dazugeh&ouml;rt</h2>
        <p>%(ein)s</p>
      </div>

%(gitter)s
    </div>
  </section>'''


def raster(einleitung, felder):
    """Die Punkte einer Seite als Raster.

       Wie viele Spalten daraus werden, entscheidet die Zahl der
       Felder - die steht als raster--3 bis raster--6 in der Klasse,
       die Aufteilung in stil.css. Jede Zeile wird voll: Bliebe ein
       Platz frei, waere er nicht leer, sondern eine graue Flaeche,
       denn die Trennlinien entstehen nicht aus Raendern an den
       Feldern, sondern aus einer Luecke von 1 px, durch die der Grund
       des Rasters durchscheint. So trifft jede Linie genau einmal,
       egal wie viele Spalten die Breite gerade hergibt."""
    return RASTER_V % dict(ein=einleitung, gitter=rastergitter(felder))


def rastergitter(felder):
    """Nur das Gitter, ohne Abschnitt und Ueberschrift. So gebaut,
       weil es an zwei Stellen gebraucht wird: in raster() fuer "Was
       dazugehoert" und in lang_abschnitt() fuer die eigenen
       Abschnitte von /webdesign/."""
    n = len(felder)
    if not 3 <= n <= 6:
        print('  ACHTUNG: %d Felder - fuer diese Zahl gibt es keine '
              'Spaltenaufteilung, das Raster bleibt einspaltig. '
              'Siehe .raster--n in css/stil.css.' % n)
    k = '\n'.join(RASTERFELD_V % dict(ikon=SINNBILD[i], k=t, v=v)
                  for i, t, v in felder)
    return RASTERGITTER_V % dict(felder=k, n=n)


def bieten(ordner, einleitung, punkte):
    """"Was dazugehoert" fuer die sieben Seiten, die den Abschnitt aus
       DIENSTE bekommen. Bis zum 24.12.2026 stand er hier als
       Fliesstext; seit /barrierefreiheit/ das Raster hat, tragen ihn
       alle acht gleich."""
    zeichen = SINNBILDER[ordner]
    assert len(zeichen) == len(punkte), \
        'SINNBILDER[%r]: %d Zeichen, aber %d Punkte' % (
            ordner, len(zeichen), len(punkte))
    return raster(einleitung,
                  [(z, k, v) for z, (k, v) in zip(zeichen, punkte)])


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
    # Ein eigener Ablauf schlaegt die Familie. Bisher hat nur
    # /ki-automatisierung/ einen: Dort geht es nicht um Entwurf und
    # Umsetzung, sondern darum, welche Felder durchgelassen werden und
    # wo ein Mensch zustimmen muss.
    if ordner in PROZESS_SEITE:
        titel, unter, schritte = PROZESS_SEITE[ordner]
    else:
        art = FAMILIE.get(ordner, 'bauen')
        titel, unter = PROZESS_KOPF[art]
        schritte = PROZESS[art]
    halte = '\n'.join(HALT_V % dict(nr=i + 1, k=k, v=v)
                      for i, (k, v) in enumerate(schritte))
    return PROZESS_V % dict(titel=titel, unter=unter, halte=halte,
                            n=len(schritte))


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
<!-- Zwei Dinge müssen vor dem ersten Bild feststehen, sonst blitzt beim
     Laden etwas Falsches auf.

     1. Das gewählte Thema. Liefe es erst unten mit navigation.js, sähe
        man bei jedem Seitenwechsel kurz das andere.

     2. Das Menü. Es steht im HTML als offene Liste, damit ohne
        JavaScript die ganze Navigation da ist; erst navigation.js macht
        daraus die Vollbildfläche und blendet sie aus. Das Skript lädt
        mit defer und läuft deshalb erst nach dem Parsen – bis dahin war
        die bildschirmhohe Liste kurz zu sehen. `js-menue-zu` schließt
        sie schon hier.

     Dazu gehört das Netz darunter: Käme navigation.js nicht an, bliebe
     das Menü ohne Knopf zum Öffnen unsichtbar. Darum nimmt der
     load-Zuhörer die Klasse wieder weg, falls navigation.js bis dahin
     nicht gelaufen ist (es setzt `js-menue`) – dann steht wieder die
     Liste da. Kein Netzverkehr, kein Cookie. -->
<script>(function(){var d=document.documentElement;
try{var t=localStorage.getItem('allywerk-thema');
if(t==='hell'||t==='dunkel')d.setAttribute('data-theme',t==='hell'?'light':'dark');}catch(e){}
d.classList.add('js-menue-zu');
addEventListener('load',function(){if(!d.classList.contains('js-menue'))d.classList.remove('js-menue-zu');});})();</script>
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

def png_masse(pfad):
    """Breite und Hoehe eines PNG, ohne Bibliothek: Im IHDR stehen sie
       als zwei Zahlen ab Byte 16. Abgelesen statt eingetragen, damit
       die Masse im Markup nicht auseinanderlaufen, wenn das Bild neu
       gerechnet wird - und die Seite beim Laden nicht springt."""
    with open(pfad, 'rb') as f:
        kopf = f.read(24)
    assert kopf[:8] == b'\x89PNG\r\n\x1a\n', '%s ist kein PNG' % pfad
    return struct.unpack('>II', kopf[16:24])


BILDSCHAU_HALT = """                  <li class="halt">
                    <h3>%(t)s</h3>
                    <p>%(x)s</p>
                  </li>"""

BILDSCHAU_V = """  <section class="band" id="%(anker)s" aria-labelledby="t2-%(anker)s">
    <div class="wegbuehne wegbuehne--3 wegbuehne--ab-null">
      <div class="wegbuehne__fenster">
        <div class="appschau">
          <div class="bahn">
            <div class="appspur">
              <div class="kopfzeile">
                <span class="augenbraue">%(augenbraue)s</span>
                <h2 id="t2-%(anker)s">%(titel)s</h2>
                <p>%(ein)s</p>
              </div>
              <ul class="appschau__liste">
%(halte)s
              </ul>
            </div>
          </div>

          <!-- Ausserhalb der Bahn: Die Geraete haengen am rechten Rand
               der Buehne, nicht an der Textspalte. Sie stehen ganz da -
               erst lief das Bild rechts hinaus und unten ueber eine
               Maske aus, beides war am 24.12.2026 nicht gewollt.

               Zwei Dateien, nicht eine: Beim Scrollen kommt erst die
               Eingabe, dann das Ergebnis. Sie wandern dabei nicht quer
               ueber die Seite - ein wanderndes Bild war beim Dashboard
               auf /webdesign/ ausdruecklich nicht gewollt. -->
          <div class="appschau__bild">
%(bilder)s
          </div>
        </div>
      </div>
    </div>
  </section>"""


# Zwei Groessen. Die Datei hat 337 Punkte je Geraet, dargestellt werden
# 191 bis 267 CSS-Pixel - auf einem Zweifach-Schirm also bis zu 534
# echte Punkte. Mit nur einer Datei rechnet der Browser dort hoch, und
# zwar glatt; die -2x-Fassung tut dasselbe mit Lanczos und einem Hauch
# Nachschaerfen (siehe bauskripte/appbild.py). Neue Einzelheiten
# entstehen dabei keine - es geht allein darum, wer hochrechnet.
#
# `sizes` nennt die *wirkliche* Darstellungsbreite, nicht die des
# Fensters: nachgemessen 191 px bei 390, 226 px bei 1000, 267 px ab
# 1200. Steht dort zu viel, laedt jedes Telefon die grosse Datei.
BILDSCHAU_MASSE = ('(min-width:75rem) 270px,'
                   '(min-width:56rem) 230px,'
                   '50vw')

BILDSCHAU_BILD = """            <picture class="appschau__geraet appschau__geraet--%(nr)d">
              <source type="image/webp" sizes="%(masse)s"
                      srcset="../img/%(datei)s.webp %(bw)dw,
                              ../img/%(datei)s-2x.webp %(bw2)dw">
              <img src="../img/%(datei)s.png" alt="%(alt)s"
                   width="%(bw)d" height="%(bh)d" loading="lazy" decoding="async">
            </picture>"""


def bildschau(ordner):
    """Die klebende Buehne mit den Geraeten daneben. Die Masse liest sie
       aus den PNG, damit sie nicht auseinanderlaufen, wenn die Bilder
       neu gerechnet werden (bauskripte/appbild.py)."""
    anker, augenbraue, titel, ein, bilder, halte = BILDBUEHNE[ordner]
    teile = []
    for nr, (datei, alt) in enumerate(bilder, 1):
        bw, bh = png_masse('img/%s.png' % datei)
        teile.append(BILDSCHAU_BILD % dict(nr=nr, datei=datei, alt=alt,
                                           bw=bw, bh=bh, bw2=bw * 2,
                                           masse=BILDSCHAU_MASSE))
    return BILDSCHAU_V % dict(
        anker=anker, augenbraue=augenbraue, titel=titel, ein=ein,
        bilder='\n'.join(teile),
        halte='\n'.join(BILDSCHAU_HALT % dict(t=t, x=x) for t, x in halte))


HALTUNG_WERKZEUG = """          <li class="werkzeug">
            <h3 class="werkzeug__name">%(name)s</h3>
            <p class="werkzeug__wofuer">%(wofuer)s</p>
          </li>"""

HALTUNG_MITTE = """  <section class="abschnitt%(tint)s" id="%(anker)s" aria-labelledby="t2-%(anker)s">
    <div class="bahn haltungmitte">
      <div class="kopfzeile kopfzeile--mitte">
        <span class="augenbraue">%(augenbraue)s</span>
        <h2 id="t2-%(anker)s">%(titel)s</h2>
%(absaetze)s
      </div>

      <!-- Die Werkzeuge stehen als Liste, nicht als Karten mit Verweis:
           Es sind fremde Dienste, und ein Verweis darauf waere Werbung
           fuer sie, nicht Auskunft fuer den Leser. -->
      <ul class="tool-raster">
%(werkzeuge)s
      </ul>
    </div>
  </section>"""

HALTUNG_PAAR = """  <section class="abschnitt%(tint)s" id="%(anker)s" aria-labelledby="t2-%(anker)s">
    <div class="bahn">
      <!-- Links die Werkzeuge, rechts das Wort. Im Markup steht das Wort
           zuerst: Auf dem Handy liegt es dann oben, und wer die Seite
           vorgelesen bekommt, hoert erst, worum es geht. Die Spalten
           tauscht das Raster ab 56 rem - dieselbe Loesung wie beim
           Kurzcheck (.paar). -->
      <div class="haltungpaar">
        <div class="kopfzeile haltungpaar__wort">
          <span class="augenbraue">%(augenbraue)s</span>
          <h2 id="t2-%(anker)s">%(titel)s</h2>
%(absaetze)s
        </div>

        <ul class="tool-raster">
%(werkzeuge)s
        </ul>
      </div>
    </div>
  </section>"""

HALTUNG_WERKZEUG = """          <li class="werkzeug">
            <h3 class="werkzeug__name">%(name)s</h3>
            <p class="werkzeug__wofuer">%(wofuer)s</p>
          </li>"""


def haltung(ordner):
    """Der Abschnitt "Transparenz und Werkzeuge" - siehe HALTUNG in
       dienste.py.

       Zwei Aufbauten: 'mitte' stellt die Ueberschrift mittig und das
       Raster in voller Breite darunter, 'paar' setzt das Raster links
       und das Wort rechts. Welcher gilt, steht in der Tabelle.

       **Ohne Tuenchung, und zwar fest.** Er steht unmittelbar hinter
       "Was dazugehoert", und das ist getuencht; zwei getuenchte
       Baender nebeneinander sehen aus wie ein einziges, doppelt hohes.
       Dass danach der Prozess ebenfalls hell ist, faellt dagegen kaum
       auf - er bringt seine eigene Spur mit."""
    anker, augenbraue, titel, absaetze, werkzeuge, aufbau = HALTUNG[ordner]
    vorgabe = HALTUNG_PAAR if aufbau == 'paar' else HALTUNG_MITTE
    tiefe = '          ' if aufbau == 'paar' else '        '
    return vorgabe % dict(
        tint='',
        anker=anker, augenbraue=augenbraue, titel=titel,
        absaetze='\n'.join('%s<p>%s</p>' % (tiefe, a) for a in absaetze),
        werkzeuge='\n'.join(HALTUNG_WERKZEUG % dict(name=n, wofuer=w)
                            for n, w in werkzeuge))


# ------------------------------------------------- die Leistungsseiten
# Vier Abschnitte je Seite, immer in derselben Reihenfolge: Kopf, "Was
# dazugehoert", Prozess, Fragen.
for ordner, gruppe, titel, kurz, pille, einleitung, punkte, knopf in DIENSTE:
    teile = [dienstkopf(gruppe, titel, kurz, knopf, ordner=ordner)]
    if ordner in SINNBILDER:
        teile.append(bieten(ordner, einleitung, punkte))
    # Eine Seite kann dahinter eine Bildbuehne haben - bisher nur /app/.
    if ordner in BILDBUEHNE:
        teile.append(bildschau(ordner))
    # ... oder einen Abschnitt ueber die eigene Haltung - bisher nur
    # /ki-automatisierung/.
    if ordner in HALTUNG:
        teile.append(haltung(ordner))
    teile.append(prozess(ordner))
    f = seitenfragen(ordner)
    if f:
        teile.append(f)
    teile.append(schluss(ordner))
    # js/weg.js steht ohnehin auf jeder Seite (siehe seite()) und
    # treibt damit auch die Bildbuehne - nichts extra noetig.
    seite(ordner, '%s – Allywerk, Köln' % entity_frei(titel),
          BESCHREIBUNG[ordner], '\n\n'.join(teile),
          skripte=('fragen.js',) if f else ())
    print('gebaut: /%s/ mit %d Abschnitten' % (ordner, len(teile)))

# ------------------------------- Seiten mit mehreren Abschnitten
# /webdesign/ hat zwei eigene Abschnitte, /barrierefreiheit/ drei. Sie
# stehen zwischen den Karten und dem Prozess. Seit dem 22.12.2026
# traegt der Kopf die h1, nicht mehr der erste Abschnitt - jeder
# Abschnitt ist jetzt eine h2 mit Sprungmarke, auch der erste.


WEG_V = '''            <li class="halt halbe">
              <h3>%(t)s</h3>
              <p>%(z)s</p>
              <ul>
%(punkte)s
              </ul>
            </li>'''

# Zwei Bogen, die sich denselben Stamm teilen. Zusammen ergeben sie
# eine Linie, die sich gabelt - der Stamm wird zweimal gezeichnet,
# deckungsgleich. Drei Pfade (Stamm plus zwei Aeste) waeren sauberer
# gedacht, liefen aber mit einem gemeinsamen --fortschritt alle drei
# gleichzeitig los: Die Aeste waeren da, bevor der Stamm ankommt.
#
# preserveAspectRatio="none" zieht das Feld 0..100 auf die wirkliche
# Breite und Hoehe. Die Enden liegen bei 24,5 und 75,5 Prozent, nicht
# bei 25 und 75: Die Mitte einer Spalte ist (Breite minus Luecke) / 4,
# und die Luecke von 1,6 rem verschiebt sie um ein halbes Prozent.
GABEL_V = '''      <div class="gabel">
        <svg class="gabel__linie" viewBox="0 0 100 100" preserveAspectRatio="none"
             aria-hidden="true" focusable="false">
          <path d="M50,0 V24 C50,58 24.5,62 24.5,100"></path>
          <path d="M50,0 V24 C50,58 75.5,62 75.5,100"></path>
        </svg>
        <ul class="gabel__halte">
%(wege)s
        </ul>
      </div>'''


def gabel(anker, titel, einleitung):
    marke, wege = GABEL[anker]
    w = '\n'.join(
        WEG_V % dict(t=t, z=z, punkte='\n'.join(
            '                <li>%s</li>' % x for x in punkte))
        for t, z, punkte in wege)
    return ('  <section class="band" aria-labelledby="t2-%(a)s">\n'
            '    <div class="wegbuehne wegbuehne--2 wegbuehne--ab-null">\n'
            '      <div class="wegbuehne__fenster">\n'
            '        <div class="bahn">\n'
            '      <div class="kopfzeile kopfzeile--mitte">\n'
            '        <span class="augenbraue">%(m)s</span>\n'
            '        <h2 id="t2-%(a)s">%(t)s</h2>\n'
            '        <p>%(e)s</p>\n'
            '      </div>\n\n'
            '%(g)s\n'
            '        </div>\n'
            '      </div>\n'
            '    </div>\n'
            '  </section>' % dict(a=anker, m=marke, t=titel, e=einleitung,
                                  g=GABEL_V % dict(wege=w)))


BALKEN_V = '''        <!-- Die Balken des Diagramms liegen nicht im Bild, sondern
             darueber: Nur so lassen sie sich beim Scrollen wachsen
             lassen. Ihre Masse sind an der aufgenommenen Seite
             gemessen und in Prozent umgerechnet - siehe
             bauskripte/balken.json. Schmuck, deshalb aria-hidden;
             das Bild darunter traegt den Alternativtext. -->
        <div class="balken" aria-hidden="true">
%(stäbe)s
        </div>'''

STAB_V = ('          <i%(d)s style="--i:%(i)d;left:%(l)s%%;bottom:%(b)s%%;'
          'width:%(w)s%%;height:%(h)s%%"></i>')


def balken(datei):
    """Die Balken als Lage ueber dem Bild. Ohne die Datei kommt nichts
       - dann steht dort einfach das Bild, wie bisher."""
    pfad = 'bauskripte/%s.json' % datei
    if not os.path.exists(pfad):
        return ''
    d = json.load(io.open(pfad, encoding='utf-8'))
    saetze = '\n'.join(
        STAB_V % dict(i=i, d=' class="dunkel"' if b['d'] else '',
                      l=b['l'], b=b['b'], w=b['w'], h=b['h'])
        for i, b in enumerate(d['balken']))
    return BALKEN_V % {'st\u00e4be': saetze}


def jpg_masse(pfad):
    """Breite und Hoehe eines JPEG, ohne Bibliothek: Die Masse stehen
       im SOF-Abschnitt, dem ersten Marker zwischen C0 und CF ausser
       C4, C8 und CC. Abgelesen statt eingetragen, aus demselben Grund
       wie bei png_masse()."""
    with open(pfad, 'rb') as f:
        d = f.read()
    i = 2
    while i < len(d):
        assert d[i] == 0xFF, '%s ist kein JPEG' % pfad
        marke = d[i+1]
        if 0xC0 <= marke <= 0xCF and marke not in (0xC4, 0xC8, 0xCC):
            hoehe, breite = struct.unpack('>HH', d[i+5:i+9])
            return breite, hoehe
        i += 2 + struct.unpack('>H', d[i+2:i+4])[0]
    raise AssertionError('keine Masse in %s' % pfad)


BREITBILD_V = '''  <section class="abschnitt%(tint)s abschnitt--boden" id="%(anker)s" aria-labelledby="t2-%(anker)s">
    <div class="bahn">
      <div class="kopfzeile kopfzeile--mitte">
        <span class="augenbraue">%(marke)s</span>
        <h2 id="t2-%(anker)s">%(titel)s</h2>
        <p>%(ein)s</p>%(cta)s
      </div>
    </div>

    <!-- Ausserhalb der Bahn: Das Bild darf breiter werden als der
         Text und klebt unten am Abschnitt. Den Uebergang macht ein
         Verlauf, siehe .bodenbild::after in stil.css. -->
    <div class="bodenbild">
      <div class="bodenbild__rahmen">
        <!-- Zwei Groessen: Das Bild steht hoechstens 1376 px breit, auf
             einem feinen Schirm braucht es dafuer die doppelte Zahl
             Bildpunkte. Mit nur einer Datei ist entweder das halbe
             Netz unnoetig belastet oder das Bild verwaschen. -->
        <picture>
          <source type="image/webp" sizes="%(masse)s"
                  srcset="../img/%(datei)s.webp %(bw)dw, ../img/%(datei)s-2x.webp %(bw2)dw">
          <img src="../img/%(datei)s.jpg" sizes="%(masse)s"
               srcset="../img/%(datei)s.jpg %(bw)dw, ../img/%(datei)s-2x.jpg %(bw2)dw"
               alt="%(alt)s" width="%(bw)d" height="%(bh)d"
               loading="lazy" decoding="async">
        </picture>
%(balken)s
      </div>
    </div>
  </section>'''

BILDPAAR_V = '''      <div class="bildpaar">
        <div class="bildpaar__wort">
          <span class="augenbraue">%(marke)s</span>
          <h2 id="t2-%(anker)s">%(titel)s</h2>
          <p>%(ein)s</p>%(cta)s
        </div>

        <picture class="bildpaar__bild">
          <source srcset="../img/%(datei)s.webp" type="image/webp">
          <img src="../img/%(datei)s.png" alt="" width="%(bw)d" height="%(bh)d"
               loading="lazy" decoding="async">
        </picture>
      </div>'''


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
    # Steht fuer die Sprungmarke eine Zeichenreihe bereit, wird daraus
    # dasselbe Raster wie bei "Was dazugehoert" - die Ueberschrift
    # bleibt dabei die des Abschnitts, oben in der kopfzeile. Sonst:
    # Text links, Ueberschrift rechts, als Absaetze statt als Liste im
    # Rahmen.
    if anker in GABEL:
        # Eine Buehne bringt ihre Huelle selbst mit: Sie klebt, und
        # dafuer muss .wegbuehne der Abschnitt von innen sein, nicht
        # ein Kasten in der Bahn.
        return gabel(anker, titel, einleitung)
    if anker in BREITBILD:
        # Der einzige Abschnitt, der seine Huelle selbst mitbringt: Das
        # Bild steht ausserhalb der Bahn, damit es breiter werden darf
        # als der Text und unten anstossen kann.
        datei, marke, alt = BREITBILD[anker]
        bw, bh = jpg_masse('img/%s.jpg' % datei)
        bw2 = jpg_masse('img/%s-2x.jpg' % datei)[0]
        return BREITBILD_V % dict(
            tint=' abschnitt--tint' if i % 2 else '',
            anker=anker, titel=titel, ein=einleitung, datei=datei, marke=marke,
            alt=alt, bw=bw, bh=bh, bw2=bw2, balken=balken('balken'),
            # Wie breit das Bild wirklich steht - danach waehlt der
            # Browser die Datei. Siehe .bodenbild in stil.css:
            # hoechstens 90rem, abzueglich der Luft links und rechts,
            # und unter 44rem ohne Luft.
            masse=('(min-width:90rem) 1376px, '
                   '(min-width:44rem) calc(100vw - 4rem), 100vw'),
            cta=cta.replace('class="knopfzeile"', 'class="knopfzeile knopfzeile--mitte"')
                   .replace('\n      ', '\n        '))
    if anker in BILDER:
        # Links das Bild, rechts das Wort. Im Markup steht das Wort
        # zuerst: Auf dem Handy liegt es dann oben, und wer die Seite
        # vorgelesen bekommt, hoert erst, worum es geht. Die Spalten
        # tauscht das Raster ab 56 rem - dieselbe Loesung wie beim
        # Kurzcheck (.paar).
        # Der Knopf gehoert in die Wortspalte, nicht unter das Paar:
        # Unter dem Bild stuende er auf halber Seitenbreite allein da,
        # weit weg von dem Satz, auf den er antwortet.
        datei, marke = BILDER[anker]
        bw, bh = png_masse('img/%s.png' % datei)
        vorgabe = BILDPAAR_V % dict(anker=anker, titel=titel, ein=einleitung,
                                    datei=datei, marke=marke, bw=bw, bh=bh,
                                    cta=cta.replace('\n      ', '\n          '))
        cta = ''
    elif anker in SINNBILDER:
        vorgabe = rastergitter([(z, k, v) for z, (k, v)
                                in zip(SINNBILDER[anker], punkte)])
        assert len(SINNBILDER[anker]) == len(punkte), \
            'SINNBILDER[%r]: %d Zeichen, aber %d Punkte' % (
                anker, len(SINNBILDER[anker]), len(punkte))
    else:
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
    # Die Abschnitte wechseln die Tuenchung ab. Womit angefangen wird,
    # haengt daran, was davor steht: Steht ein getuenchtes Raster
    # davor, faengt der erste Abschnitt hell an; sonst steht davor nur
    # der Kopf, und der ist hell.
    versatz = 0 if dazu else 1
    # Die Fragen tragen immer eine Tuenchung. Was unmittelbar davor
    # steht, darf deshalb keine haben - sonst stossen zwei getuenchte
    # Baender aneinander und sehen aus wie ein einziges, doppelt hohes.
    # Auf /webdesign/ schiebt sich der Prozess dazwischen und faengt
    # das ab; auf /barrierefreiheit/ gibt es ihn nicht.
    #
    # Gerechnet statt eingetragen: Genau das ist am 25.12.2026
    # passiert, als dort ein Abschnitt wegfiel und aus vier eigenen
    # Abschnitten drei wurden. Eine Zahl von Hand haette denselben
    # Fehler beim naechsten Mal wieder gemacht.
    if not mit_prozess and (len(tabelle) - 1 + versatz) % 2:
        versatz = 1 - versatz
    teile += [lang_abschnitt(i + versatz, *a) for i, a in enumerate(tabelle)]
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
            mit_prozess=False)
# Kein "Was dazugehoert" auf dieser Seite (Wunsch vom 24.12.2026). Der
# Abschnitt stand als Raster zwischen Kopf und Kurzcheck; sein Inhalt
# war ohnehin die Kurzfassung dessen, was in BARRIERE ausfuehrlich
# steht. Mit ihm ist BARRIERE_RASTER aus dienste.py gefallen - wer es
# zurueckholen will, findet es in der Geschichte.
