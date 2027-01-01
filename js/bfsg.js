/* Betrifft das Gesetz Ihre Seite? - drei Fragen auf /barrierefreiheit/

   Der Entscheidungsweg stammt aus dem Spickzettel, mit dem Feyza ins
   Kundengespraech geht:

     1  Koennen Verbraucher online kaufen, buchen, reservieren?
        nein -> meist nicht betroffen
        ja   -> Frage 2
     2  Zehn oder mehr Beschaeftigte?
        ja   -> wahrscheinlich betroffen
        nein -> Frage 3
     3  Umsatz oder Bilanz hoechstens 2 Mio. Euro?
        ja   -> Kleinstunternehmen mit Dienstleistung, in der Regel
                ausgenommen
        nein -> wahrscheinlich betroffen

   Ohne dieses Skript stehen die Fragen auf der Seite, darunter die
   drei moeglichen Ergebnisse als Liste: lesbar und bedienbar, nur
   ohne Rechnen. Erst hier wandert das Formular in den Dialog und die
   Klasse `js-bfsg` blendet aus, was dann doppelt waere. Der Dialog
   ist von sich aus zu und verbirgt nichts, was sonst zu sehen waere.

   <dialog> und nicht ein selbst gebauter Kasten: showModal() haelt
   den Fokus drinnen, Escape schliesst, der Rest der Seite wird inert,
   und beim Schliessen geht der Fokus von allein auf den Knopf zurueck.
   Das alles selbst zu schreiben hiesse, es schlechter zu schreiben.
   Kann der Browser kein showModal, bleibt alles, wie es ohne Skript
   waere - nachgesehen wird, nicht angenommen. */
(function () {
  var form = document.getElementById('bfsgform');
  var raus = document.getElementById('bfsgergebnis');
  var dlg = document.getElementById('bfsgdialog');
  var schlitz = document.getElementById('bfsgschlitz');
  var start = document.getElementById('bfsgstart');
  var auf = document.getElementById('bfsgoeffnen');
  var zu = document.getElementById('bfsgzu');
  var f2 = document.getElementById('bfsgf2');
  var f3 = document.getElementById('bfsgf3');
  if (!form || !raus || !dlg || !schlitz || !start || !auf || !zu || !f2 || !f3) return;
  if (typeof dlg.showModal !== 'function') return;

  /* Wohin das Ergebnis zurueckgehoert, wenn der Dialog zugeht. Ein
     Merkzettel an der Stelle, damit es dort wieder einsortiert wird
     und nicht am Ende landet. */
  var platz = document.createComment('ergebnis');
  raus.parentNode.insertBefore(platz, raus);

  document.documentElement.classList.add('js-bfsg');
  schlitz.appendChild(form);
  start.hidden = false;

  /* Diese Texte liest der Besucher. Umlaute gehoeren hier hin - in den
     Kommentaren darueber nicht, die folgen der Schreibweise des
     Projekts. Der erste Entwurf hatte "Beschaeftigte" und "hoechstens"
     auf der Seite stehen. */
  var TEXTE = {
    nein: ['gruen', 'Meist nicht betroffen',
      'Wer online keinen Vertrag schließen lässt, fällt in der Regel nicht unter ' +
      'das BFSG. Eine zugängliche Seite lohnt sich trotzdem: Sie erreicht mehr ' +
      'Besucher, und Suchmaschinen lesen dieselbe Struktur wie ein Screenreader.'],
    frei: ['gelb', 'In der Regel ausgenommen',
      'Unter zehn Beschäftigte und höchstens 2 Mio. €: Das ist ein ' +
      'Kleinstunternehmen, und für Dienstleistungen greift damit die Ausnahme. ' +
      'Achtung: Für bestimmte Produkte gilt sie nicht.'],
    ja: ['rot', 'Wahrscheinlich betroffen',
      'Dann ist der Maßstab die Norm EN 301 549, die auf WCAG 2.1 Stufe AA ' +
      'verweist, und auf die Seite gehört eine Erklärung zur Barrierefreiheit. ' +
      'Lassen Sie die Einordnung fachkundig bestätigen.']
  };

  function wert(name) {
    var g = form.elements[name];
    if (!g) return null;
    for (var i = 0; i < g.length; i++) if (g[i].checked) return g[i].value;
    return null;
  }

  function zeigen() {
    var a = wert('bfsg1'), b = wert('bfsg2'), c = wert('bfsg3');

    /* Die Folgefragen stehen erst da, wenn sie an der Reihe sind.
       hidden und nicht display:none im Stylesheet: So sind sie auch
       aus dem Tabulatorlauf und dem Screenreader heraus. */
    f2.hidden = (a !== 'ja');
    f3.hidden = !(a === 'ja' && b === 'nein');

    var schluessel = null;
    if (a === 'nein') schluessel = 'nein';
    else if (a === 'ja' && b === 'ja') schluessel = 'ja';
    else if (a === 'ja' && b === 'nein' && c === 'ja') schluessel = 'frei';
    else if (a === 'ja' && b === 'nein' && c === 'nein') schluessel = 'ja';

    raus.textContent = '';
    raus.className = 'bfsgergebnis';

    /* Das Ergebnis liegt offen, damit der Kurzcheck es ins PDF nehmen
       kann. Ein gemeinsames Objekt und kein Ereignis: Das PDF wird
       lange nach der Antwort gebaut, ein Ereignis waere da laengst
       verhallt. null, solange nichts beantwortet ist - dann laesst
       kurzcheck.js den Abschnitt weg, statt eine leere Ueberschrift
       zu drucken. */
    window.allywerkBfsg = null;
    if (!schluessel) { auf.textContent = 'Drei Fragen beantworten'; return; }

    var t = TEXTE[schluessel];
    raus.classList.add('bfsgergebnis--' + t[0], 'bfsgergebnis--da');

    /* Die Farbe allein darf das Ergebnis nicht tragen - WCAG 1.4.1.
       Deshalb steht das Urteil als Wort in der Ueberschrift, und die
       Flaeche ist nur Zugabe. */
    var h = document.createElement('p');
    h.className = 'bfsgergebnis__titel';
    h.textContent = t[1];
    var p = document.createElement('p');
    p.className = 'bfsgergebnis__text';
    p.textContent = t[2];
    raus.appendChild(h);
    raus.appendChild(p);
    auf.textContent = 'Antworten ändern';

    /* Im Dialog steht das Ergebnis unter drei Fragen und liegt dann
       unterhalb der Kante - nachgemessen bei 1000x625: von y=494 bis
       636 bei 625 Bildpunkten Fensterhoehe. Also hinscrollen, aber
       nur innerhalb des Dialogs: Liegt das Ergebnis auf der Seite,
       wuerde derselbe Aufruf die ganze Seite verspringen lassen.
       'nearest' bewegt so wenig wie noetig. */
    if (dlg.open && schlitz.contains(raus)) {
      raus.scrollIntoView({ block: 'nearest' });
    }

    window.allywerkBfsg = {
      note: t[0],
      titel: t[1],
      text: t[2],
      antworten: [
        { frage: 'Online kaufen, buchen oder reservieren?', antwort: a },
        { frage: 'Zehn oder mehr Beschäftigte?', antwort: b },
        { frage: 'Umsatz oder Bilanz höchstens 2 Mio. €?', antwort: c }
      ].filter(function (q) { return q.antwort; })
    };
  }

  /* Das Ergebnis wandert mit: im Dialog steht es unter den Fragen,
     nach dem Schliessen wieder auf der Seite. Ein Knoten, zwei Plaetze
     - zwei Kopien wuerden irgendwann auseinanderlaufen. */
  auf.addEventListener('click', function () {
    schlitz.appendChild(raus);
    dlg.showModal();
  });
  zu.addEventListener('click', function () { dlg.close(); });
  dlg.addEventListener('close', function () {
    platz.parentNode.insertBefore(raus, platz);
  });
  /* Klick auf den Grund neben dem Kasten schliesst auch. Der Dialog
     selbst fuellt die ganze Flaeche, deshalb wird geprueft, ob der
     Klick ausserhalb des inneren Kastens lag. */
  dlg.addEventListener('click', function (e) {
    if (e.target === dlg) dlg.close();
  });

  form.addEventListener('change', zeigen);
  zeigen();
})();
