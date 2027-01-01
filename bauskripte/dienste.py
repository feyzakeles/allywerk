# -*- coding: utf-8 -*-
"""Inhalte der elf Leistungsseiten. Ein Eintrag je Seite:
   (Ordner, Gruppe, Titel, Zeile fürs Raster, Pille, Einleitung, Punkte, Knopf)"""

DIENSTE = [

 ('app', 'Web &amp; App', 'App-Entwicklung',
  'Eine App dann, wenn eine Website nicht reicht &ndash; und nicht, weil gerade jede eine hat.',
  'wenn n&ouml;tig',
  'Die meisten Dinge, f&uuml;r die eine App gew&uuml;nscht wird, kann eine gute Website genauso gut. '
  'Eine eigene App lohnt sich dort, wo etwas gebraucht wird, das der Browser nicht kann &ndash; '
  'offline arbeiten, auf Kamera oder Standort zugreifen, Mitteilungen schicken. '
  'Wir sagen vorher, welcher der beiden Wege bei Ihnen der g&uuml;nstigere ist.',
  [('Erst die Frage, dann die App', 'Wir pr&uuml;fen zuerst, ob eine Website mit Startbildschirm-Symbol reicht. '
    'Das spart in vielen F&auml;llen den gr&ouml;&szlig;ten Teil der Kosten &ndash; und zwei App-Stores, die gepflegt werden wollen.'),
   ('Barrierefrei von Anfang an', 'Apps haben eigene Regeln daf&uuml;r: VoiceOver auf dem iPhone, TalkBack auf Android, '
    'Schriftgr&ouml;&szlig;en, die das Ger&auml;t vorgibt. Das geh&ouml;rt in den Entwurf, nicht in eine Nachbesserung.'),
   ('Eine Grundlage, beide Systeme', 'Wo es geht, bauen wir einmal und ver&ouml;ffentlichen f&uuml;r iPhone und Android. '
    'Das h&auml;lt die Pflege in Grenzen.'),
   ('&Uuml;bergabe inbegriffen', 'Die Zug&auml;nge zu den Stores laufen auf Ihren Namen, der Quelltext geh&ouml;rt Ihnen. '
    'Genau wie bei Hosting und Domain.')],
  'Projekt besprechen'),

 ('ux-ui', 'Web &amp; App', 'UX / UI',
  'Erst der Weg, dann die Seite: wie jemand findet, wof&uuml;r er gekommen ist.',
  'vor dem Bauen',
  'Die meisten Websites scheitern nicht an der Technik, sondern daran, dass niemand findet, wof&uuml;r er gekommen ist. Bevor eine Zeile Code entsteht, legen wir deshalb fest, welche Fragen Ihre Besucher mitbringen und in welcher Reihenfolge die Seite sie beantwortet.',
  [('Erst der Weg, dann die Seite', 'Welche Fragen bringt jemand mit, was muss er zuerst lesen, und wo steht der n&auml;chste Schritt? Daraus ergibt sich, welche Seiten es gibt &ndash; nicht umgekehrt.'),
   ('Entw&uuml;rfe, bevor gebaut wird', 'Sie sehen den Aufbau als Skizze, solange &Auml;ndern noch billig ist. Sp&auml;ter kostet dieselbe &Auml;nderung ein Vielfaches.'),
   ('Bedienung, die sich selbst erkl&auml;rt', 'Kn&ouml;pfe, die wie Kn&ouml;pfe aussehen. Formulare, die sagen, was fehlt, statt nur rot zu leuchten. Ein sichtbarer Rahmen, der zeigt, wo man gerade ist.'),
   ('Mit Maus, Finger und Tastatur gepr&uuml;ft', 'Ein Entwurf, der sich nur mit der Maus bedienen l&auml;sst, ist kein fertiger Entwurf. Das pr&uuml;fen wir, bevor etwas gebaut wird &ndash; nicht hinterher.')],
  'Entwurf besprechen'),

 ('hosting', 'Web &amp; App', 'Hosting und Domain',
  'Beides l&auml;uft auf Ihren Namen. Die Adresse geh&ouml;rt Ihnen, auch wenn wir nicht mehr zusammenarbeiten.',
  'auf Ihren Namen',
  'Wo Ihre Website liegt und wem die Adresse geh&ouml;rt, entscheidet dar&uuml;ber, wie frei Sie sp&auml;ter sind. Deshalb laufen beide auf Ihren Namen, nicht auf unseren.',
  [('Ihre Vertr&auml;ge', 'Wir richten ein und &uuml;bergeben die Zug&auml;nge. Wenn Sie morgen jemand anderen beauftragen, nehmen Sie alles mit.'),
   ('Verschl&uuml;sselung und Sicherungen', 'HTTPS, regelm&auml;&szlig;ige Sicherungen und Aktualisierungen geh&ouml;ren dazu, nicht in ein Zusatzpaket.'),
   ('Umzug inbegriffen', 'Liegt Ihre Seite heute woanders, holen wir sie um &ndash; mit Weiterleitungen, damit bestehende Verweise und Google-Treffer nicht ins Leere laufen.')],
  None),


 ('seo', 'Marketing', 'SEO',
  'Technik und Inhalt so, dass Google versteht, worum es auf Ihrer Seite geht.',
  'Technik + Inhalt',
  'Die beste Website bringt wenig, wenn niemand sie findet. Eine technisch saubere und zug&auml;ngliche Seite ist daf&uuml;r schon das halbe Fundament &ndash; Suchmaschinen lesen dieselbe Struktur wie ein Screenreader.',
  [('Technik', 'Ladezeit, Seitenstruktur, Verlinkung, Indexierung, Darstellung auf dem Handy, Search Console.'),
   ('Inhalt', 'Titel und Beschreibungen, die zur Seite passen, aussagekr&auml;ftige &Uuml;berschriften, eine Gliederung, die Menschen wie Maschinen verstehen.'),
   ('Vor Ort gefunden werden', 'Wer in K&ouml;ln sucht, soll Sie in K&ouml;ln finden: Eintr&auml;ge, Adressangaben und Seitentexte, die den Ort nennen, an dem Sie arbeiten.'),
   ('Keine Tricks', 'Wir versprechen keinen Platz eins und kaufen keine Verlinkungen. Was wir machen, h&auml;lt auch nach dem n&auml;chsten Google-Update.')],
  'Sichtbarkeit pr&uuml;fen lassen'),

 ('social-media', 'Marketing', 'Social Media',
  'Beitr&auml;ge, Bilder und Kurzvideos so aufbauen, dass sie lesbar, verst&auml;ndlich und '
  'barrierefrei ankommen &ndash; mit Alternativtexten, Untertiteln und menschlicher Freigabe.',
  'fester Rhythmus',
  'Ein gro&szlig;er Teil dessen, was t&auml;glich in den Feeds landet, schlie&szlig;t Menschen '
  'aus: Bilder ohne Alternativtext, Videos ohne Untertitel, Text, der als Grafik '
  'hineingelegt wird. Gute Arbeit im Feed erkennt man daran, dass sie auch ohne Ton '
  'funktioniert &ndash; und mit einem Screenreader.',
  [('Alternativtexte, die erkl&auml;ren',
    'Eine Bildbeschreibung sagt, was zu sehen ist und wozu es im Beitrag steht. Kein '
    'Stapel Schlagworte, kein &bdquo;Bild&ldquo; als Platzhalter &ndash; davon hat niemand '
    'etwas, auch die Suche nicht.'),
   ('Untertitel und Lesbarkeit',
    'Saubere Untertitel statt automatisch erratener. Genug Kontrast zwischen Schrift und '
    'Hintergrund. Hashtags in Binnenversalien, also #Barrierefreiheit statt '
    '#barrierefreiheit &ndash; nur so liest ein Screenreader die W&ouml;rter einzeln. Und '
    'kein Text, der als Grafik hineingelegt wird.'),
   ('Redaktionsplan und Freigabe',
    'Vorlagen und Entw&uuml;rfe liegen vorbereitet da, mit Termin und Thema. '
    'Ver&ouml;ffentlicht wird erst, wenn Sie freigegeben haben.'),
   ('Verzahnt mit Ihrer Website',
    'Beitr&auml;ge f&uuml;hren dorthin, wo Sie zu Hause sind: auf Ihre eigene Website. Ein '
    'Kanal, den Ihnen morgen jemand abschalten kann, ist kein Fundament.')],
  'Kan&auml;le besprechen'),

 ('texte-und-bilder', 'Marketing', 'Texte und Bilder',
  'Klare S&auml;tze, ohne Werbesprache &ndash; und Bilder, die schnell laden und beschrieben sind.',
  'Text und Bild',
  'Gute Technik tr&auml;gt nur, wenn auch etwas darauf steht. Texte und Bilder machen wir nach denselben Ma&szlig;st&auml;ben wie alles andere.',
  [('Texte', 'F&uuml;r die Website und f&uuml;r Beitr&auml;ge: in klaren S&auml;tzen, ohne Werbesprache, mit &Uuml;berschriften, an denen man sich entlanghangeln kann.'),
   ('Bilder', 'Zugeschnitten, komprimiert und mit Alternativtext &ndash; damit sie schnell laden und niemand vor einem leeren Rahmen sitzt.'),
   ('Leichte Sprache, wo sie n&ouml;tig ist', 'Nicht jeder Text muss das. Wo Ihr Publikum es braucht, schreiben wir eine zweite, einfachere Fassung.')],
  None),

 ('ki-automatisierung', 'KI', 'KI &amp; Automatisierung',
  'Wiederkehrende Abl&auml;ufe an kleine Programme abgeben &ndash; Entwurf statt Versand, '
  'ausgeschlossenes Modell-Training und menschliche Freigabe.',
  'neu',
  'Der Kurzcheck auf dieser Website pr&uuml;ft eine Startseite in 1,7 Sekunden und legt das '
  'Ergebnis als PDF hin &ndash; einmal gebaut, l&auml;uft er seither ohne Zutun mit. Genau so '
  'sehen die Abl&auml;ufe aus, die wir bauen: klein, nachvollziehbar und an einer Stelle, an '
  'der sonst jemand immer wieder dasselbe t&auml;te.',
  [('Pr&uuml;fen, ohne daran zu denken',
    'Kontraste, Alternativtexte, &Uuml;berschriften und Ladezeit laufen als Vorpr&uuml;fung '
    'mit, bevor etwas ver&ouml;ffentlicht wird. Kein Ersatz f&uuml;r die Pr&uuml;fung von '
    'Hand &ndash; aber die offensichtlichen Dinge gehen so gar nicht erst online.'),
   ('Alternativtexte als Entwurf',
    'Ein Sprachmodell schl&auml;gt vor, was auf einem Bild zu sehen ist. Ein Mensch liest, '
    'korrigiert und gibt frei. Ein Vorschlag ist noch kein Alternativtext &ndash; er wird '
    'erst einer, wenn jemand das Bild wirklich gesehen hat.'),
   ('Formulare, Weiterleitung und Entw&uuml;rfe',
    'Anfragen landen geb&uuml;ndelt an einer Stelle, die Felder werden getrennt, und die '
    'Antwort liegt als Entwurf im Postfach &ndash; statt als ungepr&uuml;fte automatische '
    'E-Mail beim Empf&auml;nger.'),
   ('Kein Training, kein Zwang zum gro&szlig;en Tarif',
    'Wir arbeiten &uuml;ber gesch&auml;ftliche API-Zug&auml;nge nach Verbrauch. Dort ist das '
    'Training der Modelle mit Ihren Daten ausgeschlossen; daf&uuml;r braucht es keinen '
    'teuren Enterprise-Vertrag. Der Code geh&ouml;rt Ihnen.'),
   ('Was wir nicht machen',
    'Keine ratenden Chatbots, die Kunden etwas erz&auml;hlen. Keine bindenden Zusagen ohne '
    'Freigabe. Und nichts, bei dem Daten dorthin abflie&szlig;en, wo niemand mehr '
    'nachsehen kann.')],
  'Workflow anfragen'),
]

# /webdesign/ ist die einzige Seite mit mehreren Abschnitten. Feyza wollte am
# 16.12.2026, dass Webdesign, Kurzcheck, Barrierefreiheit und Umsetzung
# zusammen unter einer Adresse stehen. Der erste Eintrag liefert die h1,
# die übrigen werden h2 mit Sprungmarke.
WEBDESIGN_EINLEITUNG = (
  'Eine Website muss zwei Dinge k&ouml;nnen: Ihre Kunden &uuml;berzeugen und Ihnen im '
  'Alltag Arbeit abnehmen. Ob neu gebaut, gepr&uuml;ft oder in Ordnung gebracht &ndash; '
  'hier steht alles, was wir an einer Website selbst machen.')

# Seit dem 18.12.2026 stehen CMS, UX/UI, SEO und Hosting nicht mehr im
# Menü – dort stehen nur noch fünf Leistungen. Damit die vier Seiten
# nicht an einem Faden hängen, trägt /webdesign/ einen zweiten
# Abschnitt, der sie nennt und verlinkt. Die Texte zieht WD_BAUSTEINE
# unten aus DIENSTE: Wer dort eine Zeile ändert, ändert sie auch hier.
WEBDESIGN = [
 # Erst, was dazugehoert - wie auf den anderen neun Seiten, gleich
 # hinter dem Kopf. Die vier Punkte stehen weiter unten: Sie werden
 # aus DIENSTE abgeleitet, und das steht erst danach im Satz.
 ('bieten', 'Was dazugeh&ouml;rt',
  'Eine Website ist nicht nur der Entwurf. Drei Dinge h&auml;ngen daran, und jedes davon '
  'machen wir selbst &ndash; hier steht, was sich dahinter verbirgt.',
  [],
  None),

 # "Neu bauen" steht seit dem 24.12.2026 danach und als Bildpaar:
 # links das Bild, rechts Augenbraue, Ueberschrift, ein Absatz und der
 # Knopf. Die vier Punkte von vorher stecken in diesem einen Absatz -
 # neben einem Bild ist eine Liste aus vier fetten Stichworten zu
 # viel. Siehe BILDER weiter unten.
 ('webdesign', 'Entwurf und Aufbau sind ein St&uuml;ck, nicht zwei.',
  'Kontraste, Fokus, &Uuml;berschriften und Formulare stehen schon im Entwurf fest &ndash; '
  'nachr&uuml;sten kostet das Dreifache. Die fertige Seite l&auml;uft auf Handy, Tablet und '
  'Rechner, l&auml;dt schnell, weil sie nicht mehr mitschleppt, als sie braucht, und arbeitet '
  'mit Ihren Farben, Ihren Bildern und Ihrer Sprache statt mit einer Vorlage. Der Code ist '
  'handgeschrieben, ohne Baukasten: Was darin steht, kann jemand anderes sp&auml;ter lesen '
  'und weiterpflegen.',
  [],
  ('../kontakt/', 'Projekt anfragen')),

 # Die Wahl des Systems, als klebende Buehne: Beim Scrollen teilt
 # sich eine Linie in zwei Wege. Der Text stand bis zum 24.12.2026 auf
 # /cms/; die Seite ist weg, die Entscheidung bleibt. Siehe GABEL.
 ('wege', 'Dasselbe Ziel: Sie pflegen Ihre Inhalte selbst',
  'Welches System das richtige ist, h&auml;ngt davon ab, wie Sie arbeiten &ndash; nicht '
  'davon, was gerade in Mode ist. Wir sagen Ihnen im Gespr&auml;ch, welches wir '
  'f&uuml;r Sie nehmen w&uuml;rden und warum.',
  [],
  None),

 # Nach Feyzas Vorlage vom 24.12.2026: Ueberschrift mittig, darunter
 # das Bild ueber die ganze Breite. Siehe BREITBILD weiter unten.
 ('redaktion', 'Inhalte pflegen, ohne jemanden zu fragen.',
  'Passt kein Baukasten, schreiben wir den Bereich hinter Ihrer Website selbst &ndash; '
  'mit genau den Einstellungen, die Sie wirklich brauchen. Ein Bild ohne '
  'Alternativtext l&auml;sst sich darin gar nicht erst speichern.',
  [],
  ('../kontakt/', 'Redaktionsbereich anfragen')),
]

# Abschnitte, die sich beim Scrollen in zwei Wege teilen. Der
# Eintrag ist (Augenbraue, [(Titel, Zeile, [Punkte]), ...]). Zwei
# Wege sind das Hoechste, was die Gabel traegt - eine Linie, die sich
# dreifach teilt, ist kein Bild mehr, sondern ein Gestruepp.
GABEL = {
 'wege': ('Zwei Wege', [
   ('WordPress', 'Das verbreitetste System der Welt, sauber aufgesetzt.',
    ['Hilfe finden Sie &uuml;berall, nicht nur bei uns',
     'So wenige Plugins wie m&ouml;glich, jedes einzelne begr&uuml;ndet',
     'Sie sind nicht an uns gebunden']),
   ('Ein eigenes, programmiert', 'Genau auf Ihre Abl&auml;ufe zugeschnitten.',
    ['Nur die f&uuml;nf Einstellungen, die Sie jede Woche brauchen',
     'Ein Bild ohne Alternativtext l&auml;sst sich gar nicht speichern',
     'Kein Plugin-Update kann etwas umwerfen']),
 ]),
}

# Abschnitte, die unten mit einem breiten Bild abschliessen. Der
# Eintrag ist (Dateiname ohne Endung, Augenbraue, Alternativtext).
#
# Der Alternativtext sagt im ersten Wort, dass es eine Darstellung mit
# erfundenen Zahlen ist. Bis zum 24.12.2026 stand das als sichtbare
# Bildunterschrift darunter; Feyza wollte sie weg, weil der Abschnitt
# wenig Text tragen soll. Im Satz bleiben muss es trotzdem: Ein
# Bildschirmfoto auf der Seite einer Agentur liest sich sonst als ein
# System, das so bei einem Kunden laeuft. Es steht jetzt zusaetzlich
# im Bildnachweis im Impressum.
BREITBILD = {
 'redaktion': (
   'redaktion', 'Ihr eigener Redaktionsbereich',
   'Beispielhafte Darstellung eines Redaktionsbereichs mit erfundenen Zahlen: links '
   'die Navigation von den Artikeln bis zu den Statistiken, oben eine Suche und ein '
   'Knopf f&uuml;r einen neuen Artikel, darunter vier Kennzahlen, ein Balkendiagramm '
   'der Ver&ouml;ffentlichungen und der Stand aller Artikel.'),
}

# Abschnitte, die statt der Absatzspalte ein Bild tragen. Der Eintrag
# ist (Dateiname ohne Endung, Augenbraue). Es gibt die Datei zweimal,
# als webp und als jpg; das <picture> nimmt, was der Browser kann.
#
# Das Bild ist Schmuck und traegt deshalb alt="" - es sagt nichts, was
# nicht daneben steht, und ein Screenreader soll es ueberspringen.
BILDER = {'webdesign': ('neu-bauen', 'Neu bauen')}

# /barrierefreiheit/ ist seit dem 18.12.2026 wieder eine eigene Seite.
# Sie war es bis zum 16.12. schon einmal, dann wurde sie zum Abschnitt
# von /webdesign/. Jetzt trägt sie drei Abschnitte: die Prüfung selbst,
# den Kurzcheck als kleinen Einstieg und die Umsetzung als das, was
# danach kommt. Dieselbe Reihenfolge, in der ein Auftrag entsteht.
BARRIERE_EINLEITUNG = 'Können Ihre Kunden einen Termin buchen, ohne die Maus zu benutzen? Der kostenlose <strong>Kurzcheck</strong> zeigt erste Auffälligkeiten. Im <strong>Detail-Check</strong> prüfe ich die Bedienung persönlich. Auf Wunsch übernehme ich die <strong>Umsetzung</strong>.'

BARRIERE = [
 # Steht vor dem Kurzcheck: Wer hier landet, will zuerst wissen, ob
 # ihn das Gesetz ueberhaupt betrifft. Die Pruefung der eigenen Seite
 # ist die zweite Frage, nicht die erste.
 ('bfsg', 'Betrifft das Gesetz Ihre Seite?',
  'Das Barrierefreiheitsst&auml;rkungsgesetz gilt seit dem 28.&nbsp;Juni&nbsp;2025. Ob es f&uuml;r Sie gilt, h&auml;ngt nicht an Ihrer Branche, sondern daran, ob Verbraucher bei Ihnen online einen Vertrag schlie&szlig;en k&ouml;nnen &ndash; und wie gro&szlig; Ihr Betrieb ist.',
  [('Worauf es ankommt', 'Ein Shop, eine Buchung, eine verbindliche Terminreservierung. Eine reine Infoseite mit Kontaktformular f&auml;llt in der Regel nicht darunter.'),
   ('Die Ausnahme', 'Kleinstunternehmen, die eine Dienstleistung erbringen: unter zehn Besch&auml;ftigte und h&ouml;chstens 2&nbsp;Mio.&nbsp;&euro; Jahresumsatz oder Bilanzsumme. F&uuml;r bestimmte Produkte gilt sie nicht.'),
   ('Was dann verlangt wird', 'Ma&szlig;stab ist die Norm EN&nbsp;301&nbsp;549, die auf WCAG&nbsp;2.1 Stufe&nbsp;AA verweist: Alternativtexte, Tastaturbedienung, Kontraste, Beschriftungen, Screenreader-Eignung. Dazu eine Erkl&auml;rung zur Barrierefreiheit auf der Seite.'),
   ('Was sonst droht', 'Verbraucher und Verb&auml;nde k&ouml;nnen sich bei der Marktaufsicht der L&auml;nder beschweren. M&ouml;glich sind die Aufforderung zur Behebung, die Untersagung des Angebots und ein Bu&szlig;geld bis 100.000&nbsp;&euro;. Dazu k&ouml;nnen Abmahnungen kommen.')],
  None),

 ('kurzcheck', 'Kurzcheck',
  'Acht Kernpunkte an Ihrer Startseite, in 1,7 Sekunden, kostenlos und ohne Anmeldung. Der schnellste Weg herauszufinden, ob sich mehr lohnt.',
  [('Was gepr&uuml;ft wird', 'Titel und Beschreibung, Sprache der Seite, Alternativtexte, &Uuml;berschriften, Kontraste, Darstellung auf dem Handy, Impressum und Datenschutzerkl&auml;rung.'),
   ('Was Sie bekommen', 'Eine Ampel auf der Seite, die Fehler im Klartext und ein PDF zum Mitnehmen.'),
   ('Was er nicht ist', 'Ein Werkzeug findet, was sich messen l&auml;sst &ndash; nicht, ob die Seite sich bedienen l&auml;sst. Der Kurzcheck ersetzt keine Pr&uuml;fung. Er sagt Ihnen, ob sich eine lohnt.')],
  None),

 ('barrierefreiheit', 'Der Detail-Check',
  '45 Pr&uuml;fpunkte nach WCAG 2.2 AA an bis zu sechs Seiten. Automatisch da, wo Maschinen zuverl&auml;ssig messen &ndash; von Hand da, wo nur ein Mensch merkt, dass etwas nicht funktioniert.',
  [('Von Hand', 'Bedienung nur mit der Tastatur, Reihenfolge des Fokus, Screenreader, Formulare und Fehlermeldungen, Bedienung auf dem Handy und mit dem Finger.'),
   ('Gemessen', 'Kontraste, &Uuml;berschriftenstruktur, Alternativtexte, Beschriftungen, Sprachauszeichnung, Ladezeit.'),
   ('Dazu: gefunden werden', 'Titel und Beschreibungen, Seitenstruktur, Verlinkung, Indexierung, Pflichtangaben.'),
   ('Was Sie bekommen', 'Einen Bericht als PDF. Jeder Befund mit Priorit&auml;t, Screenshot und einem konkreten Vorschlag &ndash; keine kryptische Technikliste, sondern etwas, das ein Team abarbeiten kann.'),
   ('Automatik allein reicht nicht', 'Es gibt Anbieter, die eine Zeile Code verkaufen und versprechen, eine Website sei damit barrierefrei. Ein Programm kann messen, ob ein Kontrast 4,5:1 erreicht. Es kann nicht beurteilen, ob ein Alternativtext das Bild beschreibt.')],
  None),

 ('umsetzung', 'Umsetzung',
  'Sie m&uuml;ssen es nicht selbst machen. Wir beheben die Befunde direkt in Ihrem System &ndash; WordPress eingeschlossen &ndash; und pr&uuml;fen am Ende nach.',
  [('Im Code oder im Redaktionssystem', 'Je nachdem, wo das Problem sitzt. Wir arbeiten an der bestehenden Seite weiter, statt sie zu ersetzen.'),
   ('Gleich mitgemacht', 'Titel, &Uuml;berschriften, Ladezeit, Google Analytics und die Search Console &ndash; was ohnehin offen liegt, richten wir dabei ein.'),
   ('Nachpr&uuml;fung inklusive', 'Am Ende steht schwarz auf wei&szlig;, was jetzt erf&uuml;llt ist und was nicht.'),
   ('Wo wir abraten', 'Steckt das Problem im Fundament &ndash; ein Baukasten, der zug&auml;ngliche Seiten gar nicht ausgeben kann &ndash;, sagen wir das und bauen lieber neu, statt teuer um etwas herumzuarbeiten, das nicht tragen kann.')],
  None),
]

# Ein Zeichen je Punkt, in der Reihenfolge der Punkte in DIENSTE. Nicht
# in die Tabellen selbst geschrieben: Dieselben Tabellen tragen auch
# /webdesign/ und /barrierefreiheit/ als Fliesstext, und ein drittes
# Feld in jedem Tupel muesste dort ueberall mitgeschleppt werden.
#
# Die Zeichen sind Schmuck und tragen aria-hidden; jedes Feld sagt im
# Titel selbst, worum es geht. Dass eines zweimal vorkommt - ein Bild
# bleibt ein Bild -, ist deshalb kein Problem.
SINNBILDER = {
 'app':                ['frage', 'stimme', 'geraete', 'schluessel'],
 'ux-ui':              ['weg', 'stift', 'zeiger', 'tastatur'],
 'hosting':            ['schluessel', 'schild', 'umzug'],
 'seo':                ['code', 'absatz', 'ort', 'haken'],
 'social-media':       ['bild', 'untertitel', 'kalender', 'kette'],
 'texte-und-bilder':   ['absatz', 'bild', 'sprechblase'],
 'ki-automatisierung': ['kreislauf', 'bild', 'weg', 'schluessel', 'verboten'],
 # Die beiden Abschnitte von /webdesign/ stehen hier mit ihrer
 # Sprungmarke, nicht mit einem Ordner: Die Seite wird ueber
 # lange_seite() gebaut, und dort heisst der Schluessel anker.
 # /webdesign/ steht hier mit der Sprungmarke seines Abschnitts, nicht
 # mit einem Ordner: Die Seite wird ueber lange_seite() gebaut, und dort
 # heisst der Schluessel anker. "Neu bauen" bleibt bewusst Fliesstext -
 # eine Seite, zwei Raster waere zweimal dieselbe Geste.
 'bieten':             ['weg', 'lupe', 'server'],
}

# Der Kurzcheck ist seit dem 18.12.2026 kein eigener Ordner mehr.
# Das Werkzeug selbst – Formular, Ampel, Befunde, PDF – steht im
# Abschnitt #kurzcheck dieser Seite; /check/ leitet dorthin weiter.
# Die drei Stichpunkte oben erklären, was es tut, der Block hier tut es.
# Die Kennungen sind dieselben wie vorher unter /check/, weil
# js/kurzcheck.js sie beim Namen sucht.
WD_BAUSTEINE_KURZCHECK = '''      <!-- Links das Feld, rechts der Text. Im Markup steht der Text
           zuerst: Auf dem Handy liegt er dann oben, und wer mit der
           Tastatur kommt, hat gelesen, was passiert, bevor er im Feld
           landet. Die Spalten tauscht erst das Raster ab 56rem. -->
      <div class="paar">
        <div class="paar__wort">
          <span class="augenbraue">Kostenlos &middot; ohne Anmeldung</span>
          <h2 id="t2-kurzcheck">Kurzcheck <span class="paar__hell">in 1,7 Sekunden.</span></h2>
          <p class="paar__vor">Acht Kernpunkte an Ihrer Startseite. Der schnellste Weg herauszufinden, ob sich eine Pr&uuml;fung lohnt.</p>
          <p>Gepr&uuml;ft werden Titel und Beschreibung, die Sprache der Seite, Alternativtexte, &Uuml;berschriften, Formularfelder sowie Impressum und Datenschutzerkl&auml;rung. Sie bekommen eine Auswertung in Zahlen, die Fehler im Klartext und ein PDF zum Mitnehmen.</p>
          <p>Ein Werkzeug findet, was sich messen l&auml;sst &ndash; nicht, ob die Seite sich bedienen l&auml;sst. Der Kurzcheck ersetzt keine Pr&uuml;fung. Er sagt Ihnen, ob sich eine lohnt.</p>
        </div>

        <div class="paar__tat">
          <form class="pruefform" id="pruefform" novalidate>
            <div class="pruefform__zeile">
              <label class="pruefform__label" for="adresse">Adresse Ihrer Website</label>
              <input class="pruefform__feld" id="adresse" name="adresse" type="url" inputmode="url"
                     placeholder="beispiel.de" autocomplete="url" aria-describedby="adresse-hinweis">
              <p class="pruefform__hinweis" id="adresse-hinweis">Gepr&uuml;ft wird nur die Startseite. Ohne <code>https://</code> geht auch.</p>
            </div>
            <button class="knopf knopf--voll" id="losknopf" type="submit">Kostenlos pr&uuml;fen</button>
          </form>

          <p class="pruefstand" id="pruefstand" role="status" aria-live="polite"></p>
        </div>
      </div>

      <section class="ergebnis" id="ergebnis" hidden aria-labelledby="ergebnis-titel">
        <div class="ergebnis__kopf">
          <span class="ampel" id="ampel" aria-hidden="true"></span>
          <div>
            <h3 id="ergebnis-titel" tabindex="-1">Ergebnis</h3>
            <p class="ergebnis__adresse" id="ergebnis-adresse"></p>
          </div>
        </div>
        <!-- Das Ergebnis in Zahlen. Der Ring ist Schmuck: Die Zahl steht
             mitten darin als Text, jeder Balken tr&auml;gt seinen Wert als
             Ziffer daneben. Wer den Ring nicht sieht, verliert nichts. -->
        <div class="bilanz">
          <div class="bilanz__ring">
            <svg viewBox="0 0 120 120" aria-hidden="true" focusable="false">
              <circle class="bilanz__bahn" cx="60" cy="60" r="52"></circle>
              <circle class="bilanz__bogen" id="bilanz-bogen" cx="60" cy="60" r="52"></circle>
            </svg>
            <p class="bilanz__zahl">
              <strong id="bilanz-zahl">0&#8239;%</strong>
              <span id="bilanz-bezug">erf&uuml;llt</span>
            </p>
          </div>
          <div class="bilanz__seite">
            <ul class="bilanz__gruppen" id="bilanz-gruppen"></ul>
            <p class="bilanz__fussnote">Gelb z&auml;hlt halb.</p>
          </div>
        </div>

        <div class="dringend" id="dringend" hidden>
          <h4 class="dringend__titel" id="dringend-titel">Die dringendsten Punkte</h4>
          <ol class="dringend__liste" id="dringend-liste"></ol>
        </div>

        <div class="ergebnis__knoepfe">
          <button class="knopf knopf--rand" id="pdfknopf" type="button">Als PDF speichern</button>
        </div>

        <!-- Steht im Ergebnisblock und ist damit erst nach einer
             gelaufenen Pr&uuml;fung da. Der Pfeil wippt, um den Blick nach
             unten zu ziehen; bei prefers-reduced-motion und bei Ruhe
             steht er still und bleibt ein gew&ouml;hnlicher Verweis.

             Ziel ist der ganze Block, nicht die Detail-Check-Karte
             darin: Beim Sprung auf die Karte stand die &Uuml;berschrift
             "Und wie wird das behoben?" oberhalb des Bildrands. -->
        <p class="hinunter">
          <a href="#weiter">
            <span>Weiter zum Detail-Check</span>
            <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 5v13M6 13l6 6 6-6"/></svg>
          </a>
        </p>
      </section>

      <!-- Zwei Wege, und zwar immer beide: Der eine sagt, was wirklich
           los ist, der andere r&auml;umt es weg. Auch wenn alles gr&uuml;n ist,
           bleibt der Satz stehen, dass ein Werkzeug nur die H&auml;lfte sieht
           - gerade dann. -->
      <section class="weiter" id="weiter" hidden aria-labelledby="weiter-titel">
        <h3 id="weiter-titel">Und wie wird das behoben?</h3>
        <p class="weiter__vor" id="weiter-vor">Der Kurzcheck sagt Ihnen, <strong>was</strong> auff&auml;llt. Er kann aber nur lesen, was im Quelltext steht. Ob sich Ihre Seite mit der Tastatur bedienen l&auml;sst, ob ein Screenreader sie versteht, ob die Kontraste reichen &ndash; daf&uuml;r muss ein Mensch die Seite wirklich benutzen.</p>
        <div class="weiter__wege">
          <article class="weiter__weg">
            <p class="weiter__augen">Erst verstehen</p>
            <h4>Detail-Check</h4>
            <p>Rund 100 Einzelpr&uuml;fungen auf sechs Seiten, automatisch und von Hand, mit einem L&ouml;sungsweg zu jedem Befund, einem Ma&szlig;nahmenplan nach Wirkung und Aufwand, einem halbst&uuml;ndigen Gespr&auml;ch und einer Nachkontrolle nach vier Wochen.</p>
            <p class="weiter__preis"><strong>149&nbsp;&euro;</strong> <span>einmalig, bis 6 Seiten</span></p>
            <a class="knopf knopf--voll" href="mailto:info@allywerk.de?subject=Detail-Check%20anfragen">Detail-Check anfragen</a>
          </article>
          <article class="weiter__weg">
            <p class="weiter__augen">Oder gleich beheben</p>
            <h4>Umsetzung</h4>
            <p>Sie m&uuml;ssen es nicht selbst machen. Wir beheben die Befunde direkt in Ihrem System &ndash; WordPress eingeschlossen &ndash; und pr&uuml;fen am Ende nach. Am Ende steht schwarz auf wei&szlig;, was jetzt erf&uuml;llt ist und was nicht.</p>
            <p class="weiter__preis"><strong>Nach Aufwand</strong> <span>fester Preis im Angebot</span></p>
            <a class="knopf knopf--rand" href="#umsetzung">Was dazugeh&ouml;rt</a>
          </article>
        </div>
      </section>
      <section class="aw-praxis" id="hoerprobe" aria-labelledby="praxis-titel">
        <span class="augenbraue">Vorher und nachher</span>
        <h2 id="praxis-titel">Welcher Termin ist gemeint?</h2>
        <p>Sie möchten am Dienstag um 10 Uhr einen Termin buchen. Stellen Sie sich vor, Sie hören nur die Schaltflächen, während Sie mit der Tabulatortaste durch die Buchung gehen.</p>
        <div class="aw-proben">
          <article>
            <h3>Vorher</h3>
            <div class="aw-ansage">„Buchen, Schaltfläche. Buchen, Schaltfläche.“</div>
            <p>Beide Schaltflächen haben einen Namen. Beim Anhören bleibt offen, welche Uhrzeit Sie auswählen.</p>
            <button type="button" class="knopf knopf--rand" data-probe="Vorher" hidden>Vorher anhören</button>
          </article>
          <article>
            <h3>Nachher</h3>
            <div class="aw-ansage">„Dienstag, 10 Uhr buchen, Schaltfläche. Dienstag, 11 Uhr buchen, Schaltfläche.“</div>
            <p>Jetzt hören Sie bei jedem Termin die Uhrzeit. Die erste Schaltfläche führt zu Ihrem Wunschtermin.</p>
            <button type="button" class="knopf knopf--voll" data-probe="Nachher" hidden>Nachher anhören</button>
          </article>
        </div>
        <p class="aw-hinweis">Vereinfachtes Hörbeispiel mit der Sprachausgabe Ihres Browsers. Die tatsächliche Ansage hängt vom Screenreader und seinen Einstellungen ab.</p>
        <p role="status" id="aw-tonstatus"></p>
        <div class="aw-vergleich">
          <h3>Was erkennt der Kurzcheck?</h3>
          <p>Er sucht im Quelltext zum Beispiel nach fehlenden Beschriftungen von Formularfeldern. Ob eine vorhandene Beschriftung im richtigen Moment weiterhilft, bleibt offen.</p>
          <h3>Was prüfe ich persönlich?</h3>
          <p>Im Detail-Check gehe ich den Buchungsweg mit Tastatur und Screenreader durch. Ich prüfe, ob Sie den Termin auswählen, Eingabefehler erkennen und die Buchung abschließen können.</p>
        </div>
      </section>

      <section class="aw-wege" aria-labelledby="aw-wege-titel">
        <span class="augenbraue">Leistungen im Überblick</span>
        <h2 id="aw-wege-titel">Wie möchten Sie weitermachen?</h2>
        <div class="aw-karten">
          <article>
            <small>01 / Überblick</small><h3>Kurzcheck</h3>
            <p>Sie sehen, was an Ihrer Startseite auffällt. Den Bericht können Sie direkt als PDF speichern.</p>
            <strong>Kostenlos</strong><a href="#kurzcheck">Startseite prüfen <span aria-hidden="true">↑</span></a>
          </article>
          <article>
            <small>02 / Selbst beheben</small><h3>Detail-Check</h3>
            <p>Sie oder Ihr Team erhalten für jeden Befund einen Lösungsweg und einen Plan für die Reihenfolge der Änderungen.</p>
            <strong>149 € · bis zu 6 Seiten</strong><a href="#barrierefreiheit">Prüfumfang ansehen <span aria-hidden="true">↓</span></a>
          </article>
          <article>
            <small>03 / Beheben lassen</small><h3>Umsetzung</h3>
            <p>Ich ändere Ihre bestehende Website direkt im Code oder in WordPress. Danach dokumentiere ich, was behoben ist und was offen bleibt.</p>
            <strong>Festpreis nach Angebot</strong><a href="#umsetzung">Zur Umsetzung <span aria-hidden="true">↓</span></a>
          </article>
        </div>
      </section>'''

# Karten der Übersicht /leistungen/, die zu keiner eigenen Seite gehören:
# (Ziel relativ zur Wurzel, Gruppe, Titel, Zeile, Pille)
EXTRA_KARTEN = [
 ('check/',                      'Webdesign', 'Kurzcheck', 'Acht Kernpunkte an Ihrer Startseite, in 1,7 Sekunden, ohne Anmeldung.', 'kostenlos'),
 ('webdesign/',                  'Webdesign', 'Webdesign', 'Entwurf und Aufbau als ein St&uuml;ck, zug&auml;nglich von der ersten Zeile an.', 'neu gebaut'),
 ('webdesign/#barrierefreiheit', 'Webdesign', 'Barrierefreiheit', '45 Pr&uuml;fpunkte nach WCAG 2.2 AA, von Hand gepr&uuml;ft, Bericht als PDF.', '45 + 6'),
 ('webdesign/#umsetzung',        'Webdesign', 'Umsetzung', 'Wir beheben die Befunde selbst, direkt in Ihrem System, und pr&uuml;fen nach.', 'bis 15 Seiten'),
]

# Der Kurzcheck liegt schon unter /check/ – er bekommt keine zweite Seite,
# steht im Raster aber mit.
KURZCHECK = ('check', 'Web &amp; App', 'Kurzcheck',
  'Acht Kernpunkte an Ihrer Startseite, in Sekunden, ohne Anmeldung.',
  'kostenlos')

# Beschreibungen für den <head>. Von Hand, weil automatisch gekürzte
# Einleitungen mitten im Satz abbrachen. Höchstens 160 Zeichen.
BESCHREIBUNG = {
 'webdesign': 'Websites neu bauen, nach WCAG 2.2 AA von Hand prüfen und in Ordnung bringen – plus kostenloser Kurzcheck. Köln.',
 'app': 'App-Entwicklung aus Köln: erst prüfen, ob eine Website reicht – wenn nicht, barrierefrei für iPhone und Android. Stores und Quelltext gehören Ihnen.',
 'barrierefreiheit': 'Barrierefreiheit prüfen und beheben: 45 Prüfpunkte nach WCAG 2.2 AA, von Hand getestet. Kurzcheck kostenlos, Bericht als PDF, Umsetzung dazu. Köln.',
 'ux-ui': 'Erst der Weg, dann die Seite: Aufbau und Bedienung entwerfen, bevor gebaut wird – geprüft mit Maus, Finger und Tastatur. Köln.',
 'hosting': 'Hosting und Domain laufen auf Ihren Namen, nicht auf unseren. HTTPS, regelmäßige Sicherungen und der Umzug Ihrer alten Seite inbegriffen. Köln.',
 'seo': 'Technisches und inhaltliches SEO: Ladezeit, Seitenstruktur, Titel und Überschriften – ohne Tricks und ohne gekaufte Verlinkungen. Köln.',
 'social-media': 'Beiträge nach Redaktionsplan, mit Alternativtext und Untertiteln. Dieselbe Sorgfalt wie auf Ihrer Website. Köln.',
 'texte-und-bilder': 'Texte in klaren Sätzen ohne Werbesprache, Bilder zugeschnitten, komprimiert und mit Alternativtext. Auf Wunsch in leichter Sprache. Köln.',
 'ki-automatisierung': 'Prüfungen, die bei jeder Änderung mitlaufen, und Alternativtexte, die das Feld vorschlägt. KI entwirft, freigegeben wird von Hand. Köln.',
}


# Bausteine für die Abschnitte von /webdesign/, nach Sprungmarke. Was hier
# steht, ersetzt die <ul class="grenzen"> des jeweiligen Abschnitts.
WD_BAUSTEINE = {
 'barrierefreiheit': '''      <!-- Nach einem Referenzbild von Feyza, 23.12.2026: links die
           &Uuml;berschrift und das Berichtsfenster, rechts ein Bogen mit
           nummerierten Halten. Die Ziffern sitzen auf der Kurve - ihr
           Versatz und der Pfad kommen aus derselben Formel, siehe
           .bogen in stil.css.

           Die Buehne steht innerhalb der Bahn, nicht darum herum: Der
           Abschnitt wird von lang_abschnitt() gebaut und bringt seine
           Bahn schon mit. position:sticky stoert das nicht. -->
      <div class="wegbuehne wegbuehne--4">
        <div class="wegbuehne__fenster">
          <div class="pruefpaar">
            <div class="pruefpaar__wort">
              <span class="augenbraue">Was wir ansehen</span>
              <h2 id="t2-barrierefreiheit">Der Detail-Check</h2>
              <p class="pruefpaar__vor">45 Pr&uuml;fpunkte nach WCAG 2.2 AA an bis zu sechs Seiten. Automatisch da, wo Maschinen zuverl&auml;ssig messen &ndash; von Hand da, wo nur ein Mensch merkt, dass etwas nicht funktioniert.</p>
    <div class="fenster" role="img" aria-label="Auszug aus einem Pr&uuml;fbericht, Seite 3 von 6: Fokus auf allen Links sichtbar, erf&uuml;llt nach Kriterium 2.4.7. Eine &Uuml;berschriftenstufe &uuml;bersprungen, nicht erf&uuml;llt nach 1.3.1. Formular meldet Fehler im Klartext, erf&uuml;llt nach 3.3.1. Kontrast des Nebentexts 3,8 zu 1, nicht erf&uuml;llt, n&ouml;tig sind 4,5 zu 1. Bedienung mit der Tastatur von Hand gepr&uuml;ft und erf&uuml;llt.">
      <div class="fenster__leiste" aria-hidden="true">
        <span class="fenster__punkt"></span>
        <span class="fenster__punkt"></span>
        <span class="fenster__punkt"></span>
        <span class="fenster__adresse">bericht &middot; seite 3 von 6</span>
      </div>
      <div class="fenster__inhalt" aria-hidden="true">
        <p class="zeile zeile--ok"><span class="zeile__symbol">&#10003;</span> Fokus sichtbar <span class="zeile__wert">2.4.7</span></p>
        <p class="zeile zeile--fehler"><span class="zeile__symbol">!</span> Stufe &uuml;bersprungen <span class="zeile__wert">1.3.1</span></p>
        <p class="zeile zeile--ok"><span class="zeile__symbol">&#10003;</span> Fehler im Klartext <span class="zeile__wert">3.3.1</span></p>
        <p class="zeile zeile--fehler"><span class="zeile__symbol">!</span> Kontrast Nebentext <span class="zeile__wert">3,8:1</span></p>
        <p class="zeile zeile--ok"><span class="zeile__symbol">&#10003;</span> Mit Tastatur bedienbar <span class="zeile__wert">von Hand</span></p>
      </div>
    </div>
              <p class="pruefpaar__nach"><strong>Automatik allein reicht nicht.</strong> Ein Programm kann messen, ob ein Kontrast 4,5:1 erreicht. Es kann nicht beurteilen, ob ein Alternativtext das Bild beschreibt. Wer eine Zeile Code verkauft und Barrierefreiheit verspricht, verkauft eine Behauptung.</p>
            </div>

            <div class="bogen bogen--4">
              <!-- Der Bogen ist Schmuck: Die Ziffern stehen als Text in
                   den Halten, die Reihenfolge steht in der <ol>. -->
              <svg class="bogen__linie" viewBox="0 0 100 100" preserveAspectRatio="none"
                   aria-hidden="true" focusable="false">
                <path d="M0,0 Q200,50 0,100" pathLength="1"></path>
              </svg>
              <ol class="bogen__halte">
              <li class="halt bogen__halt">
                <span class="halt__zahl" aria-hidden="true">01</span>
                <div class="halt__wort">
                  <h3 class="halt__titel">Von Hand</h3>
                  <p class="halt__text">Bedienung nur mit der Tastatur, Reihenfolge des Fokus, Screenreader, Formulare und Fehlermeldungen, Bedienung auf dem Handy und mit dem Finger.</p>
                </div>
              </li>
              <li class="halt bogen__halt">
                <span class="halt__zahl" aria-hidden="true">02</span>
                <div class="halt__wort">
                  <h3 class="halt__titel">Gemessen</h3>
                  <p class="halt__text">Kontraste, &Uuml;berschriftenstruktur, Alternativtexte, Beschriftungen, Sprachauszeichnung, Ladezeit.</p>
                </div>
              </li>
              <li class="halt bogen__halt">
                <span class="halt__zahl" aria-hidden="true">03</span>
                <div class="halt__wort">
                  <h3 class="halt__titel">Dazu: gefunden werden</h3>
                  <p class="halt__text">Titel und Beschreibungen, Seitenstruktur, Verlinkung, Indexierung, Pflichtangaben.</p>
                </div>
              </li>
              <li class="halt bogen__halt">
                <span class="halt__zahl" aria-hidden="true">04</span>
                <div class="halt__wort">
                  <h3 class="halt__titel">Jeder Befund so</h3>
                  <p class="halt__text">Kriterium, Ampel, Messwert &ndash; dazu Screenshot und ein konkreter Vorschlag. Keine kryptische Technikliste, sondern etwas, das ein Team abarbeiten kann.</p>
                </div>
              </li>
              </ol>
            </div>
          </div>
        </div>
      </div>''',
}


# Die Seiten, die /webdesign/ nennt. Reihenfolge wie im Projekt: erst
# der Weg, dann das Gefundenwerden, dann der Ort, an dem alles liegt.
# /cms/ stand hier bis zum 24.12.2026 an zweiter Stelle. Titel und Zeile stammen aus DIENSTE, damit hier
# nichts eigenes steht, das veralten kann.
WEGE = ['ux-ui', 'seo', 'hosting']
_zeile = dict((d[0], (d[2], d[3])) for d in DIENSTE)

# Seit dem 24.12.2026 keine Liste in einem Rahmen mehr, sondern
# dieselben Rasterfelder wie ueberall - der Titel ist der Verweis. Die
# Punkte werden in die Tabelle nachgetragen; lang_abschnitt() baut
# daraus das Raster, weil 'bieten' in SINNBILDER steht.
_i = [e[0] for e in WEBDESIGN].index('bieten')
WEBDESIGN[_i] = WEBDESIGN[_i][:3] + (
    [('<a href="../%s/">%s</a>' % (o, _zeile[o][0]), _zeile[o][1]) for o in WEGE],
    WEBDESIGN[_i][4])

WD_BAUSTEINE_BFSG = '''      <!-- Drei Fragen, die den Entscheidungsweg aus dem
           Kundengespraech abbilden.

           Mit JavaScript stehen sie in einem Dialog: Der Knopf oeffnet
           ihn, showModal() haelt den Fokus darin und Escape schliesst
           ihn. Ohne JavaScript stehen sie hier auf der Seite, dazu die
           drei moeglichen Ergebnisse als Liste - lesbar und bedienbar,
           nur ohne Rechnen. Der Dialog ist im Grundzustand von sich aus
           zu; er verbirgt also nichts, was sonst zu sehen waere. -->
      <div class="bfsgcheck">
        <p><a class="knopf knopf--voll" href="../bfsg-relevanzcheck/">BFSG-Relevanzcheck starten</a></p>
        <p class="bfsgstart" id="bfsgstart" hidden>
          <button class="knopf knopf--rand" type="button" id="bfsgoeffnen">
            Im Kurzcheck beantworten</button>
        </p>

        <form class="bfsgfragen" id="bfsgform">
          <fieldset class="bfsgfrage" id="bfsgf1">
            <legend><span class="bfsgfrage__nr" aria-hidden="true">1</span>
              K&ouml;nnen Privatkunden bei Ihnen online kaufen, buchen oder
              verbindlich reservieren?</legend>
            <div class="bfsgwahl">
              <label><input type="radio" name="bfsg1" value="ja"> Ja</label>
              <label><input type="radio" name="bfsg1" value="nein"> Nein</label>
            </div>
            <p class="bfsgfrage__folge">Nein hei&szlig;t: meist nicht betroffen &ndash;
               eine reine Infoseite oder ein Angebot nur f&uuml;r Gesch&auml;ftskunden.</p>
          </fieldset>

          <fieldset class="bfsgfrage" id="bfsgf2">
            <legend><span class="bfsgfrage__nr" aria-hidden="true">2</span>
              Hat Ihr Betrieb zehn oder mehr Besch&auml;ftigte?</legend>
            <div class="bfsgwahl">
              <label><input type="radio" name="bfsg2" value="ja"> Ja</label>
              <label><input type="radio" name="bfsg2" value="nein"> Nein</label>
            </div>
            <p class="bfsgfrage__folge">Ja hei&szlig;t: kein Kleinstunternehmen,
               die Ausnahme greift nicht.</p>
          </fieldset>

          <fieldset class="bfsgfrage" id="bfsgf3">
            <legend><span class="bfsgfrage__nr" aria-hidden="true">3</span>
              Liegt Ihr Jahresumsatz oder Ihre Bilanzsumme bei h&ouml;chstens
              2&nbsp;Mio.&nbsp;&euro;?</legend>
            <div class="bfsgwahl">
              <label><input type="radio" name="bfsg3" value="ja"> Ja</label>
              <label><input type="radio" name="bfsg3" value="nein"> Nein</label>
            </div>
            <p class="bfsgfrage__folge">Ja hei&szlig;t zusammen mit Frage&nbsp;2:
               Kleinstunternehmen mit Dienstleistung, in der Regel ausgenommen.</p>
          </fieldset>
        </form>

        <div class="bfsgergebnis" id="bfsgergebnis" role="status" aria-live="polite"></div>

        <ul class="bfsgfaelle">
          <li><strong>Meist nicht betroffen</strong> Kein Vertragsabschluss online.
              Barrierefreiheit lohnt sich trotzdem: mehr Besucher, und
              Suchmaschinen lesen dieselbe Struktur wie ein Screenreader.</li>
          <li><strong>In der Regel ausgenommen</strong> Kleinstunternehmen, das eine
              Dienstleistung erbringt &ndash; unter zehn Besch&auml;ftigte und
              h&ouml;chstens 2&nbsp;Mio.&nbsp;&euro;.</li>
          <li><strong>Wahrscheinlich betroffen</strong> Dann gilt EN&nbsp;301&nbsp;549
              mit WCAG&nbsp;2.1 Stufe&nbsp;AA, und auf die Seite geh&ouml;rt eine
              Erkl&auml;rung zur Barrierefreiheit.</li>
        </ul>

      </div>

      <dialog class="bfsgdialog" id="bfsgdialog" aria-labelledby="bfsgdialog-titel">
        <div class="bfsgdialog__innen">
          <div class="bfsgdialog__kopf">
            <h3 id="bfsgdialog-titel">Betrifft das Gesetz Ihre Seite?</h3>
            <button class="bfsgdialog__x" type="button" id="bfsgzu">
              <span class="nur-sr">Schlie&szlig;en</span>
              <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6 6l12 12M18 6L6 18"/></svg>
            </button>
          </div>
          <div id="bfsgschlitz"></div>
          <p class="bfsgdialog__recht">Orientierung auf Grundlage Ihrer Angaben,
             keine Rechtsberatung.</p>
        </div>
      </dialog>'''

WD_BAUSTEINE['bfsg'] = WD_BAUSTEINE_BFSG
WD_BAUSTEINE['kurzcheck'] = WD_BAUSTEINE_KURZCHECK


# /barrierefreiheit/#umsetzung: Text links, Ueberschrift rechts, und der
# Text ohne Kasten. Aus den vier Stichpunkten sind Absaetze geworden -
# es waren nie vier gleichartige Dinge, sondern vier Saetze darueber,
# wie gearbeitet wird. Nichts davon ist unterwegs verlorengegangen.
WD_BAUSTEINE['umsetzung'] = '''      <div class="wortpaar">
        <div class="wortpaar__kopf">
          <span class="augenbraue">Beheben lassen</span>
          <h2 id="t2-umsetzung">Umsetzung</h2>
        </div>
        <div class="wortpaar__text">
          <p>Sie m&uuml;ssen es nicht selbst machen. Wir beheben die Befunde direkt in Ihrem System &ndash; WordPress eingeschlossen &ndash; und pr&uuml;fen am Ende nach.</p>
          <p>Ob im Code oder im Redaktionssystem, h&auml;ngt davon ab, wo das Problem sitzt. Wir arbeiten an der bestehenden Seite weiter, statt sie zu ersetzen. Was dabei ohnehin offen liegt, richten wir gleich mit ein: Titel, &Uuml;berschriften, Ladezeit, Google Analytics und die Search Console.</p>
          <p>Am Ende steht schwarz auf wei&szlig;, was jetzt erf&uuml;llt ist und was nicht. Die Nachpr&uuml;fung geh&ouml;rt dazu, sie kostet nicht extra.</p>
          <p>Steckt das Problem im Fundament &ndash; ein Baukasten, der zug&auml;ngliche Seiten gar nicht ausgeben kann &ndash;, sagen wir das. Dann bauen wir lieber neu, statt teuer um etwas herumzuarbeiten, das nicht tragen kann.</p>
        </div>
      </div>
      <aside class="aw-betreuung" aria-labelledby="aw-betreuung-titel">
        <div><h3 id="aw-betreuung-titel">Was passiert nach dem nächsten Update?</h3>
        <p>Neue Formulare oder ein geändertes Menü können die Bedienung erschweren. Wenn Sie regelmäßige Nachprüfungen wünschen, besprechen wir, welche Seiten und Abläufe dafür wichtig sind.</p></div>
        <a class="knopf knopf--rand" href="../kontakt/">Betreuung anfragen</a>
      </aside>'''


# ------------------------------------------------------------ Prozess
# Drei Abläufe für zehn Seiten, nicht zehn erfundene. Was wir bauen,
# was wir prüfen und was wir in Gang bringen, läuft jeweils gleich ab –
# eine Seite, die sich einen eigenen Ablauf ausdenkt, erzählt nur etwas.
#
# Die Schritte sagen, was wir tun, nicht was der Kunde davon hat. Was
# versprochen wird, steht in den Punkten darüber; hier steht die
# Reihenfolge.
# Die Augenbraue traegt normalerweise die Gruppe aus DIENSTE ("Web &
# App", "Marketing", "KI"). Wo ein Eintrag hier steht, gilt er statt
# dessen: die Nummer der Kachel auf der Startseite.
#
# Nicht fuer alle Seiten moeglich - ux-ui, hosting, seo und
# texte-und-bilder stehen auf der Startseite nicht als eigene Kachel
# und haben deshalb keine Nummer. 02 (Barrierefreiheit) und 03 (App)
# gaebe es, sie sind nur noch nicht gewuenscht worden.
# ------------------------------------------- Transparenz und Werkzeuge
# Ein eigener Abschnitt auf /ki-automatisierung/ (25.12.2026). Er sagt,
# was die Seite sonst nur verspricht: dass wir KI selbst benutzen, und
# wofuer nicht. Eine Agentur, die Automatisierung verkauft und
# verschweigt, womit sie arbeitet, verkauft eine Haltung, die sie
# selbst nicht hat.
#
# Die Werkzeuge stehen mit Namen da. Das ist eine Festlegung: Wechselt
# eines, muss diese Liste mitwandern.
#
# (Anker, Augenbraue, Titel, [Absaetze], [(Werkzeug, wofuer)], Aufbau)
#
# Aufbau 'mitte' stellt die Ueberschrift mittig und das Raster in voller
# Breite darunter; 'paar' setzt das Raster links und das Wort rechts.
# Feyza wollte am 25.12.2026 beides: 'paar' auf /social-media/, und auf
# /ki-automatisierung/ sollte es bleiben, wie es war.
HALTUNG = {

 'ki-automatisierung': ('haltung', 'Transparenz',
  'Wir nutzen KI auch selbst &ndash; offen und begrenzt.',
  ['Bei Allywerk geh&ouml;rt KI zum Arbeitsalltag: beim Strukturieren, bei der '
   'Vorarbeit am Code, bei ersten Entw&uuml;rfen und bei Vorpr&uuml;fungen. Das zu '
   'verschweigen w&auml;re albern &ndash; und es w&auml;re das Gegenteil dessen, was wir '
   'Ihnen hier empfehlen.',
   'Drei Dinge bleiben von Hand: die Pr&uuml;fung auf Barrierefreiheit nach '
   'WCAG&nbsp;2.2&nbsp;AA, rechtlich bedeutsame Angaben &ndash; und die Verantwortung '
   'f&uuml;r das, was am Ende dasteht. Ein Modell kann vorschlagen; geradestehen kann '
   'es nicht.'],
  [('ChatGPT', 'Vorpr&uuml;fungen und Entw&uuml;rfe'),
   ('Claude', 'Strukturieren und Vorarbeit am Code'),
   ('Gemini', 'Bildbeschreibungen und Vorschl&auml;ge'),
   ('Perplexity', 'Recherche mit Quellenangabe'),
   ('Midjourney', 'Bildentw&uuml;rfe'),
   ('Adobe Firefly', 'Bildentw&uuml;rfe und Freisteller'),
   ('ElevenLabs', 'Sprachaufnahmen'),
   ('Make', 'Webhooks und Formular-Weiterleitung')], 'mitte'),

 'social-media': ('haltung', 'Transparenz',
  'Wir nutzen KI auch f&uuml;r Vorarbeit &ndash; die Freigabe bleibt Handarbeit.',
  ['KI darf hier mitarbeiten: beim Strukturieren, bei ersten Entw&uuml;rfen f&uuml;r Text '
   'und Alternativtext, bei der Rohfassung von Untertiteln. Das spart die Arbeit, die '
   'niemand vermisst.',
   'Was von Hand bleibt, ist das, woran man einen Kanal erkennt: die Tonlage, die '
   'Richtigkeit der Angaben, die Kontraste &ndash; und die Verantwortung f&uuml;r das, was '
   'ver&ouml;ffentlicht wird.'],
  [('Redaktion und Planung', 'Themenkalender, Entw&uuml;rfe und Freigabestand'),
   ('Untertitel und Ton', 'Rohfassungen, Schnittkontrolle und Lesbarkeit'),
   ('Grafik und Layout', 'Kontraste, Lesbarkeit und saubere Exporte'),
   ('KI &uuml;ber die Schnittstelle', 'Entw&uuml;rfe und Alt-Text-Vorschl&auml;ge, kein '
    'blindes Ver&ouml;ffentlichen')], 'paar'),

}


KOPFTEXT = {
 'webdesign':          'Leistung &middot; 01',
 'barrierefreiheit':   'Leistung &middot; 02',
 'app':                'Leistung &middot; 03',
 'ki-automatisierung': 'Leistung &middot; 04',
 'social-media':       'Leistung &middot; 05',
}


FAMILIE = {
 'app': 'bauen', 'ux-ui': 'bauen', 'hosting': 'bauen',
 'texte-und-bilder': 'bauen', 'webdesign': 'bauen',
 'barrierefreiheit': 'pruefen',
 'seo': 'wirken', 'social-media': 'wirken', 'ki-automatisierung': 'wirken',
}

PROZESS = {
 'bauen': [
  ('Gespr&auml;ch', 'Wir sehen uns an, was Sie haben und was fehlt, und sagen offen, '
   'ob sich der Aufwand lohnt. Kostet nichts.'),
  ('Entwurf', 'Aufbau und Gestaltung als Skizze, solange &Auml;ndern noch billig ist. '
   'Sie geben frei, bevor wir bauen.'),
  ('Umsetzung', 'Gebaut wird von Hand, zug&auml;nglich von der ersten Zeile an &ndash; '
   'nicht als Nachbesserung am Ende.'),
  ('&Uuml;bergabe', 'Zug&auml;nge, Quelltext und eine kurze Einweisung in Ihrer Sprache. '
   'Alles l&auml;uft auf Ihren Namen.'),
 ],
 'pruefen': [
  ('Gespr&auml;ch', 'Wir sehen uns die Seite kurz an und sagen offen, was zu erwarten ist. '
   'Kostet nichts.'),
  ('Angebot', 'Fester Preis, fester Umfang, feste Seitenzahl. '
   'Keine &Uuml;berraschungen auf der Rechnung.'),
  ('Pr&uuml;fung', 'Erst automatisch &uuml;ber alle Seiten, dann von Hand an den wichtigsten.'),
  ('Bericht', 'PDF mit jedem Befund: was ist los, warum st&ouml;rt es, was tun, wie dringend.'),
  ('Nachpr&uuml;fung', 'Wenn Ihr Team die Punkte abgearbeitet hat, pr&uuml;fen wir nach '
   'und halten fest, was jetzt steht.'),
 ],
 'wirken': [
  ('Gespr&auml;ch', 'Wir sehen uns an, wo Sie heute stehen und was Sie erreichen wollen. '
   'Kostet nichts.'),
  ('Bestandsaufnahme', 'Was ist vorhanden, was fehlt, was bringt am meisten. '
   'Nachvollziehbar, nicht aus dem Bauch.'),
  ('Umsetzung', 'Wir arbeiten die Punkte ab und sagen vorher, '
   'was wie lange dauert.'),
  ('Auswertung', 'Nach ein paar Wochen sehen wir gemeinsam nach, was sich bewegt hat '
   '&ndash; und was nicht.'),
 ],
}

# Ein eigener Ablauf fuer /ki-automatisierung/. Sonst teilen sich die
# Seiten drei Ablaeufe nach FAMILIE - zehn erfundene waeren zehnmal
# dieselbe Erzaehlung. Hier ist er wirklich ein anderer: Es geht nicht
# um Entwurf und Umsetzung, sondern darum, welche Felder ueberhaupt
# durchgelassen werden und wo ein Mensch zustimmen muss. Das laesst
# sich in "Gespraech, Bestandsaufnahme, Umsetzung, Auswertung" nicht
# ehrlich unterbringen.
PROZESS_SEITE = {

 'ki-automatisierung': (
  'So gehen wir vor',
  'Vier Schritte, und der dritte ist der, an dem die meisten Abl&auml;ufe scheitern.',
  [('Engpass kl&auml;ren',
    'Welche Handgriffe wiederholen sich, wie oft, und was kostet ein Fehler darin? '
    'Manches lohnt die Automatisierung nicht &ndash; das sagen wir dann auch.'),
   ('Felder und Schutz',
    'Wir legen fest, welche Datenfelder &uuml;berhaupt durchgelassen werden, trennen die '
    'Zug&auml;nge voneinander und schreiben auf, was passiert, wenn ein Schritt fehlschl&auml;gt.'),
   ('Test und Freigabe',
    'Die Grenzf&auml;lle werden durchgespielt, nicht nur der gute Fall. Und wir pr&uuml;fen, '
    'ob die Entwurfs-Stopps wirklich halten &ndash; dass nichts hinausgeht, das niemand gelesen hat.'),
   ('&Uuml;bergabe und Nachschau',
    'Sie bekommen den Ablauf dokumentiert, in Ihren Zug&auml;ngen. Nach einigen Wochen sehen '
    'wir gemeinsam nach, was in der Praxis klemmt, und justieren nach.')]),

 'social-media': (
  'So gehen wir vor',
  'Vier Schritte &ndash; und der zweite ist der, den die meisten &uuml;berspringen.',
  [('Ziel und Kan&auml;le',
    'Wof&uuml;r die Kan&auml;le da sein sollen und welche davon es wirklich braucht. Drei '
    'gepflegte Kan&auml;le sind mehr wert als sechs verwaiste.'),
   ('Leitplanken',
    'Farben und Kontraste, die Regel f&uuml;r Alternativtexte, die Schreibweise der '
    'Hashtags, die Vorlagen f&uuml;r Bild und Video. Einmal festgelegt, gilt es f&uuml;r '
    'jeden Beitrag &ndash; auch f&uuml;r die, die Sie selbst schreiben.'),
   ('Entwurf und Pr&uuml;fung',
    'Beitr&auml;ge werden vorbereitet, gepr&uuml;ft und Ihnen vorgelegt. '
    'Ver&ouml;ffentlicht wird erst nach Ihrer Freigabe.'),
   ('Auswertung',
    'Nach einigen Wochen sehen wir nach, was gelesen wurde und was nicht &ndash; und '
    'sch&auml;rfen nach. Ohne Zahlen, die gut aussehen und nichts bedeuten.')]),

}


PROZESS_KOPF = {
 'bauen':   ('So gehen wir vor', 'Vier Schritte, und Sie wissen nach jedem, woran Sie sind.'),
 'pruefen': ('F&uuml;nf Schritte', 'Von der ersten Einsch&auml;tzung bis zur Nachpr&uuml;fung.'),
 'wirken':  ('So gehen wir vor', 'Vier Schritte, und nach jedem steht etwas Nachpr&uuml;fbares.'),
}

# --------------------------------------------- Die Bildbuehne auf /app/
# Text links, das Handy rechts, und die drei Saetze kommen beim
# Scrollen nacheinander - dieselbe Mechanik wie die Gabel auf
# /webdesign/ (js/weg.js), nur mit einem Bild daneben.
#
# Das Bild ist eine Darstellung, kein Kundenprojekt: Die App und alle
# Zahlen darin sind erfunden. Das steht im Alternativtext und im
# Bildnachweis im Impressum - sichtbar auf der Seite steht es nicht,
# weil eine Bildunterschrift "Beispiel" am 24.12.2026 ausdruecklich
# nicht gewollt war.
#
# (Anker, Augenbraue, Titel, Einleitung, [(Datei, Alternativtext)],
#  [(Titel, Text)])
#
# Die Bilder erscheinen beim Scrollen nacheinander: erst die Eingabe,
# dann das Ergebnis - so wie in dem Beispielvideo, das Feyza am
# 24.12.2026 geschickt hat. Was sich darin *im* Bildschirm bewegt, geht
# mit einem Foto nicht; dafuer muesste die Oberflaeche als HTML
# nachgebaut werden.
#
# Entwurf vom 24.12.2026, von Feyza noch nicht gegengelesen.
BILDBUEHNE = {

 'app': ('koennen', 'Wof&uuml;r sich eine App lohnt', 'Was der Browser nicht kann.',
  'F&uuml;r fast alles reicht eine Website, die man sich auf den Startbildschirm legt. '
  'Drei Dinge bleiben &uuml;brig &ndash; und genau daf&uuml;r gibt es eine App.',
  # Zwei Bilder, zwei Alternativtexte. Beide tragen den Hinweis, dass
  # nichts davon echt ist - wer nur eines von beiden vorgelesen
  # bekommt, soll es trotzdem erfahren.
  [('app-fahrt-1',
    'Beispielhafte Darstellung einer App, Bildschirm &bdquo;Fahrt erfassen&ldquo;: '
    'PKW mit Benzin gew&auml;hlt, Start und Ziel auf einer Karte, 28 Kilometer bei '
    '6,4 Litern auf 100 Kilometer, unten der Knopf &bdquo;Aussto&szlig; berechnen&ldquo;. '
    'Kein Kundenprojekt &ndash; die App und alle Zahlen darin sind erfunden.'),
   ('app-fahrt-2',
    'Derselbe Entwurf, Bildschirm &bdquo;Ergebnis&ldquo;: 5,8 Kilogramm Kohlendioxid '
    'f&uuml;r die Fahrt, darunter drei Vergleiche &ndash; Bus 1,4 Kilogramm, Bahn 0,8 '
    'Kilogramm, Fahrrad null &ndash; und ein Angebot, den Aussto&szlig; auszugleichen. '
    'Kein Kundenprojekt &ndash; die Werte sind Beispielzahlen, nicht nachgerechnet.')],
  [('Offline weiterarbeiten',
    'Im Keller, im Zug, auf der Baustelle: erfassen, auch wenn kein Netz da ist, '
    'und &uuml;bertragen, sobald wieder eins da ist.'),
   ('Kamera, Standort, Mitteilungen',
    'Was das Ger&auml;t kann, steht einer App offen. Der Browser darf davon nur '
    'einen Teil &ndash; und auf jedem System einen anderen.'),
   ('Nach den Regeln des Systems bedienbar',
    'VoiceOver auf dem iPhone, TalkBack auf Android, Schriftgr&ouml;&szlig;en, die das '
    'Ger&auml;t vorgibt. Das geh&ouml;rt in den Entwurf, nicht in eine Nachbesserung.')]),

}


# ------------------------------------------------------------- Fragen
# Je Seite drei. Entwürfe vom 22.12.2026, von Feyza noch nicht
# gegengelesen – keine Preise, keine Zusagen, keine Rechtsauskunft.
FRAGEN_SEITE = {

 'app': [
  ('Brauche ich wirklich eine App?',
   '<p>Oft nicht. Die meisten W&uuml;nsche lassen sich mit einer guten Website erf&uuml;llen, '
   'die man sich auf den Startbildschirm legen kann. Eine eigene App lohnt sich dort, wo der '
   'Browser an seine Grenzen kommt: offline arbeiten, Kamera, Standort, Mitteilungen.</p>'
   '<p>Wir sagen Ihnen das vorher &ndash; auch dann, wenn die Antwort gegen einen Auftrag spricht.</p>'),
  ('Eine App f&uuml;r iPhone <em>und</em> Android?',
   '<p>Wo es geht, bauen wir einmal und ver&ouml;ffentlichen f&uuml;r beide Systeme. Das h&auml;lt '
   'die Pflege in Grenzen. Wo ein System etwas Eigenes braucht, sagen wir vorher, was das '
   'zus&auml;tzlich bedeutet.</p>'),
  ('Wem geh&ouml;ren App und Quelltext?',
   '<p>Ihnen. Die Zug&auml;nge zu den App-Stores laufen auf Ihren Namen, der Quelltext '
   'geh&ouml;rt Ihnen &ndash; genau wie bei Hosting und Domain.</p>'),
  ('Wie wird eine App barrierefrei?',
   '<p>Jedes der beiden Systeme bringt seine eigenen Regeln mit: VoiceOver auf dem '
   'iPhone, TalkBack auf Android, und die Schriftgr&ouml;&szlig;e, die der Mensch im '
   'Ger&auml;t eingestellt hat &ndash; eine App, die bei 200&nbsp;Prozent zerf&auml;llt, '
   'ist nicht fertig.</p>'
   '<p>Das geh&ouml;rt in den Entwurf, nicht in einen Nachtrag. Kontraste, ein sichtbarer '
   'Fokus und Bedienelemente, die gro&szlig; genug zum Treffen sind, lassen sich am '
   'Anfang festlegen; hinterher sind sie ein Umbau.</p>'),
  ('Nutzen Sie bei der App-Entwicklung KI &ndash; und landen Daten oder Quelltext im Training?',
   '<p>KI hilft beim Entwurf und bei der Struktur, und wir sagen das offen. Gepr&uuml;ft '
   'und freigegeben wird von Hand &ndash; was ein Modell vorschl&auml;gt, geht nicht '
   'ungelesen in eine App, die Menschen t&auml;glich benutzen.</p>'
   '<p>Weder Ihre Daten noch Ihr Quelltext gehen ins Training. Wir arbeiten &uuml;ber '
   'gesch&auml;ftliche Schnittstellen, bei denen das ausgeschlossen ist, und geben nur '
   'weiter, was die Aufgabe braucht. Mehr dazu unter '
   '<a href="../ki-automatisierung/#haltung">KI &amp; Automatisierung</a>.</p>'),
 ],


 'ux-ui': [
  ('Was ist der Unterschied zwischen UX und UI?',
   '<p>UX ist der Weg: welche Fragen jemand mitbringt und in welcher Reihenfolge die Seite sie '
   'beantwortet. UI ist, wie das Ergebnis aussieht und sich bedienen l&auml;sst. Das eine ohne '
   'das andere ergibt selten etwas Brauchbares.</p>'),
  ('Bekomme ich Entw&uuml;rfe zu sehen, bevor gebaut wird?',
   '<p>Ja. Sie sehen den Aufbau als Skizze, solange &Auml;ndern noch billig ist. Dieselbe '
   '&Auml;nderung kostet sp&auml;ter ein Vielfaches.</p>'),
  ('Warum vor dem Bauen und nicht danach?',
   '<p>Weil die meisten Websites nicht an der Technik scheitern, sondern daran, dass niemand '
   'findet, wof&uuml;r er gekommen ist. Welche Seiten es gibt, ergibt sich aus dem Weg &ndash; '
   'nicht umgekehrt.</p>'),
 ],

 'hosting': [
  ('Wem geh&ouml;rt meine Domain?',
   '<p>Ihnen. Hosting und Domain laufen auf Ihren Namen, nicht auf unseren. Wir richten ein '
   'und &uuml;bergeben die Zug&auml;nge.</p>'),
  ('Was passiert, wenn wir nicht mehr zusammenarbeiten?',
   '<p>Sie nehmen alles mit. Weil die Vertr&auml;ge auf Ihren Namen laufen, brauchen Sie dazu '
   'nichts von uns &ndash; und k&ouml;nnen morgen jemand anderen beauftragen.</p>'),
  ('Kann meine bestehende Seite umziehen?',
   '<p>Ja, der Umzug geh&ouml;rt dazu. Mit Weiterleitungen, damit bestehende Verweise und '
   'Google-Treffer nicht ins Leere laufen.</p>'),
 ],

 'seo': [
  ('Garantieren Sie Platz eins bei Google?',
   '<p>Nein &ndash; und niemand kann das seri&ouml;s. Wir machen die Technik sauber, die Inhalte '
   'verst&auml;ndlich und die Struktur nachvollziehbar. Das ist, was in unserer Hand liegt. Wer '
   'Platz eins verspricht, verkauft Ihnen etwas anderes.</p>'),
  ('Wie lange dauert es, bis sich etwas tut?',
   '<p>Meist Wochen bis Monate, nicht Tage. Technische Fehler wirken schneller, Inhalte '
   'brauchen l&auml;nger. Wir sagen vorher, was wir erwarten, und sehen nach ein paar Wochen '
   'gemeinsam nach, was davon eingetreten ist.</p>'),
  ('Was hat Barrierefreiheit mit SEO zu tun?',
   '<p>Mehr, als man denkt. Suchmaschinen lesen dieselbe Struktur wie ein Screenreader: '
   '&Uuml;berschriften, Alternativtexte, verst&auml;ndliche Verweise. Eine zug&auml;ngliche Seite '
   'ist deshalb schon das halbe Fundament.</p>'),
 ],

 'social-media': [
  ('&Uuml;bernehmen Sie das Ver&ouml;ffentlichen?',
   '<p>Auf Wunsch ja &ndash; aber nie ungefragt. Beitr&auml;ge liegen fertig vor, mit '
   'Termin und Alternativtext; hinaus gehen sie erst, wenn Sie freigegeben haben. Wer '
   'einen Kanal in fremde H&auml;nde gibt, soll wenigstens wissen, was dort '
   'erscheint.</p>'),
  ('Warum Alternativtext und Untertitel ausgerechnet im Feed?',
   '<p>Weil dort die meisten Bilder und Videos liegen und die wenigsten beschrieben '
   'sind. Untertitel helfen nicht nur geh&ouml;rlosen Menschen: Der gr&ouml;&szlig;te '
   'Teil aller Videos im Feed wird ohne Ton angesehen. Ein Beitrag ohne Untertitel ist '
   'dort einfach ein stummer Beitrag.</p>'),
  ('Schreibt bei Ihnen KI die Beitr&auml;ge allein?',
   '<p>Nein. Sie darf strukturieren, erste Entw&uuml;rfe liefern und Untertitel in einer '
   'Rohfassung vorschlagen. Tonlage, Angaben und Freigabe bleiben von Hand &ndash; ein '
   'Kanal, der nach niemandem klingt, klingt nach nichts.</p>'),
  ('Werden Kundendaten ins Training einer KI gegeben?',
   '<p>Nein. Wir arbeiten &uuml;ber gesch&auml;ftliche Schnittstellen, bei denen das '
   'Training mit den &uuml;bergebenen Daten ausgeschlossen ist. Mehr dazu steht unter '
   '<a href="../ki-automatisierung/#haltung">KI &amp; Automatisierung</a>.</p>'),
  ('Was bringt mir das, wenn die Website schon steht?',
   '<p>Die Kan&auml;le f&uuml;hren dorthin zur&uuml;ck. Eine gepflegte Website und ein '
   'Feed, der auf sie zeigt, arbeiten in dieselbe Richtung &ndash; ein Kanal ohne Ziel '
   'sammelt Aufmerksamkeit ein und l&auml;sst sie wieder fallen.</p>'),
 ],

 'texte-und-bilder': [
  ('Schreiben Sie auch, wenn die Website von jemand anderem ist?',
   '<p>Ja. Texte und Bilder h&auml;ngen nicht daran, wer die Seite gebaut hat.</p>'),
  ('Was ist Leichte Sprache, und brauche ich das?',
   '<p>Eine zweite, einfachere Fassung desselben Textes &ndash; kurze S&auml;tze, bekannte '
   'W&ouml;rter, ein Gedanke je Satz. Nicht jeder Text muss das. Wo Ihr Publikum es braucht, '
   'schreiben wir sie zus&auml;tzlich.</p>'),
  ('Was macht einen guten Alternativtext aus?',
   '<p>Er sagt, was auf dem Bild zu sehen ist und warum es dort steht &ndash; nicht '
   '&bdquo;Bild&ldquo; und nicht der Dateiname. Rein schm&uuml;ckende Bilder bekommen bewusst '
   'keinen, damit sie beim Vorlesen nicht st&ouml;ren.</p>'),
 ],

 'ki-automatisierung': [
  ('Landen unsere Daten im Training einer KI?',
   '<p>Nein. Wir arbeiten &uuml;ber gesch&auml;ftliche API-Zug&auml;nge, und dort ist das '
   'Training der Modelle mit den &uuml;bergebenen Daten ausgeschlossen. Dazu kommt ein '
   'zweiter Riegel: Vor dem Schritt, der ein Modell &uuml;berhaupt erreicht, werden die '
   'Felder gefiltert &ndash; hin&uuml;ber geht nur, was die Aufgabe wirklich braucht.</p>'),
  ('M&uuml;ssen wir daf&uuml;r einen Enterprise-Tarif buchen?',
   '<p>Nein. Abrechnung nach Verbrauch &uuml;ber die Schnittstelle reicht f&uuml;r die '
   'allermeisten Abl&auml;ufe. Die gro&szlig;en Vertr&auml;ge l&ouml;sen Probleme, die ein '
   'kleines Unternehmen selten hat.</p>'),
  ('Schreibt bei Ihnen am Ende eine Maschine die Texte oder die E-Mails?',
   '<p>Nein. Entwurf statt Versand: Was ein Modell vorschl&auml;gt, liegt als Entwurf im '
   'Postfach und geht erst hinaus, wenn ein Mensch es gelesen hat. Ein Vorschlag spart '
   'Zeit, ein ungepr&uuml;fter Text kostet Vertrauen.</p>'),
  ('Nutzt Allywerk selbst KI?',
   '<p>Ja, und das sagen wir offen: f&uuml;r Routine, f&uuml;r Struktur und f&uuml;r erste '
   'Entw&uuml;rfe. Nicht an eine Maschine geht die Pr&uuml;fung nach '
   'WCAG&nbsp;2.2&nbsp;AA, gehen rechtlich bedeutsame Angaben &ndash; und geht die '
   'Verantwortung f&uuml;r das Ergebnis.</p>'),
  ('Was automatisieren Sie nicht?',
   '<p>Keine Chatbots, die Kundenfragen raten &ndash; eine falsch beantwortete Frage kostet '
   'mehr als eine unbeantwortete. Und nichts, was danach niemand mehr nachvollziehen '
   'kann.</p>'),
 ],

 'webdesign': [
  ('Was kostet eine Website?',
   '<p>Das h&auml;ngt vom Umfang ab &ndash; wie viele Seiten, wie viel Text, ob ein '
   'Redaktionsbereich dazugeh&ouml;rt. Sie bekommen vorher einen festen Preis f&uuml;r einen '
   'festen Umfang, keine Abrechnung nach Aufwand.</p>'),
  ('Warum von Hand gebaut und nicht aus einem Baukasten?',
   '<p>Weil Baukasten-Vorlagen die Barrieren mitliefern, die wir sonst beheben: Kontraste, die '
   'nicht reichen, Bedienung, die nur mit der Maus geht, Quelltext, an den man nicht '
   'herankommt. Was wir bauen, k&ouml;nnen wir auch reparieren.</p>'),
  ('Kann ich die Seite hinterher selbst &auml;ndern?',
   '<p>Ja, wenn Sie das m&ouml;chten. Dazu geh&ouml;rt ein Redaktionsbereich &ndash; entweder '
   'WordPress oder einer, den wir f&uuml;r Sie programmieren.</p>'),
  ('Pr&uuml;fen Sie auch nach WCAG&nbsp;2.2&nbsp;AA und BFSG?',
   '<p>Ja &ndash; und zwar nicht am Ende, sondern von der ersten Zeile an. Kontraste, '
   'Bedienung nur mit der Tastatur, sichtbarer Fokus, saubere &Uuml;berschriften und '
   'Formulare, die ihre Fehler im Klartext melden: Das steht schon im Entwurf fest. '
   'Nachr&uuml;sten kostet das Dreifache.</p>'
   '<p>Wie die Pr&uuml;fung im Einzelnen abl&auml;uft, steht unter '
   '<a href="../barrierefreiheit/">Barrierefreiheit</a>.</p>'),
  ('Nutzen Sie beim Webdesign KI &ndash; und landen Kundendaten im Training?',
   '<p>KI ja, und wir sagen es offen: f&uuml;r Vorarbeit, f&uuml;r Struktur und f&uuml;r '
   'erste Entw&uuml;rfe im Code. Gepr&uuml;ft und verantwortet wird von Hand &ndash; ein '
   'Modell kann vorschlagen, geradestehen kann es nicht.</p>'
   '<p>Im Training landen Ihre Daten nicht. Wir arbeiten &uuml;ber gesch&auml;ftliche '
   'Schnittstellen, bei denen das ausgeschlossen ist, und geben ohnehin nur weiter, was '
   'die Aufgabe braucht. Mehr dazu unter '
   '<a href="../ki-automatisierung/#haltung">KI &amp; Automatisierung</a>.</p>'),
 ],

 'barrierefreiheit': [
  ('Betrifft mich das BFSG &uuml;berhaupt?',
   '<p>Das Barrierefreiheitsst&auml;rkungsgesetz gilt seit dem 28. Juni 2025 f&uuml;r viele '
   'Angebote an Verbraucher. Ob Ihres dazugeh&ouml;rt, h&auml;ngt von Ihrem Gesch&auml;ft und '
   'Ihrer Gr&ouml;&szlig;e ab.</p><p>Wir sagen Ihnen, was wir an Ihrer Seite sehen. Eine '
   'verbindliche Auskunft dar&uuml;ber, ob das Gesetz f&uuml;r Sie gilt, bekommen Sie von einer '
   'Anwaltskanzlei &ndash; nicht von uns.</p>'),
  ('Was kostet eine Pr&uuml;fung?',
   '<p>Sie bekommen vorher einen festen Preis f&uuml;r eine feste Seitenzahl. Der Kurzcheck auf '
   'dieser Website kostet nichts und zeigt Ihnen in ein paar Sekunden, wo Sie ungef&auml;hr '
   'stehen.</p>'),
  ('Reicht ein automatischer Test nicht?',
   '<p>Nein. Werkzeuge finden einen Teil der Barrieren zuverl&auml;ssig &ndash; fehlende '
   'Alternativtexte, zu schwache Kontraste &ndash; und den Rest gar nicht. Ob ein Alternativtext '
   '<em>stimmt</em>, ob die Reihenfolge Sinn ergibt, ob man mit der Tastatur ans Ziel kommt: '
   'Das sieht nur ein Mensch. Deshalb erst automatisch &uuml;ber alle Seiten, dann von Hand an '
   'den wichtigsten.</p>'),
  ('Was bringt der Detail-Check im Vergleich zur Umsetzung?',
   '<p>Der Detail-Check sagt, was ist: 45 Pr&uuml;fpunkte nach WCAG&nbsp;2.2&nbsp;AA an bis '
   'zu sechs Seiten, dazu ein Bericht mit Ma&szlig;nahmenplan und eine Nachkontrolle. '
   'Damit wissen Sie, woran Sie sind &ndash; auch dann, wenn Sie die Arbeit selbst '
   'machen oder machen lassen.</p>'
   '<p>Die Umsetzung behebt, was dort steht, direkt in Ihrem System. Eine Grenze gibt es '
   'dabei: Wenn das Fundament keine Barrierefreiheit hergibt &ndash; ein Baukasten etwa, '
   'der sich nicht in die Tastaturbedienung hineinreden l&auml;sst &ndash;, sagen wir das, '
   'statt daran herumzuflicken.</p>'),
  ('Nutzt Allywerk bei Pr&uuml;fungen oder Berichten KI &ndash; und gehen Daten ins Training?',
   '<p>KI hilft bei Struktur und Vorarbeit, und wir sagen das offen. Was sie nicht tut: '
   'pr&uuml;fen. Ob ein Alternativtext das Bild beschreibt, ob die Reihenfolge des Fokus '
   'einen Sinn ergibt, ob eine Fehlermeldung verst&auml;ndlich ist &ndash; das entscheidet '
   'ein Mensch, und derselbe Mensch verantwortet den Bericht.</p>'
   '<p>Ins Training gehen Ihre Daten nicht: Wir arbeiten &uuml;ber gesch&auml;ftliche '
   'Schnittstellen, bei denen das ausgeschlossen ist, und geben nur weiter, was die '
   'Aufgabe braucht. Mehr dazu unter '
   '<a href="../ki-automatisierung/#haltung">KI &amp; Automatisierung</a>.</p>'),
 ],
}
