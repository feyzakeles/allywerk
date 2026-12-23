/* Texte tauchen auf, wenn sie ins Bild kommen.

   Überschriften, Augenbrauen, Einleitungen, der Text auf den Kacheln
   und die Fragen steigen ein Stück herein und blenden dabei auf.
   Dieselbe Kurve wie die Hero-Zeilen, damit die Seite eine Handschrift
   hat.

   **Der Ruhezustand ist der fertige.** Im Stylesheet steht der Text
   sichtbar und an seinem Platz; erst dieses Skript setzt
   `js-auftritt` auf <html> und `auftritt` auf die Elemente. Ohne
   Skript und bei prefers-reduced-motion steht einfach alles da. Ein
   Text, der unsichtbar hängenbleibt, wäre der schlimmste denkbare
   Fehler.

   **Warum weder Scroll-Zeitleiste noch Beobachter.** Zwei Anläufe am
   22.12.2026, beide mit demselben Ergebnis – unsichtbarer Text:

   `animation-timeline: view()` wäre die eleganteste Lösung und käme
   ohne Skript aus. Es gibt sie aber erst ab Chrome 115, Safari 26 und
   Firefox 144; wer sie nicht hat, sieht gar keinen Effekt.

   Ein `IntersectionObserver` meldet nur Zustandswechsel. Springt ein
   Element zwischen zwei Bildern vollständig vorbei – ein Schwung am
   Rad, ein Sprung auf eine Sprungmarke –, bleibt sein Zustand von
   „nicht im Bild" auf „nicht im Bild", und der Beobachter feuert nie.
   Nachgemessen: Bei zügigem Scrollen blieben so 5 bis 17 von 22 Texten
   für immer unsichtbar.

   Hier wird deshalb bei jedem Bild nachgesehen, was eingetreten ist.
   Das ist dieselbe Technik wie beim Zähler der fünf Schritte
   (js/leiste.js) und kann nichts überspringen: Es zählt die Lage, nicht
   ein Ereignis. Gebremst über requestAnimationFrame, und die Liste
   schrumpft mit jedem Auftritt – ist sie leer, melden sich die Zuhörer
   wieder ab. */
(function () {
  if (!window.matchMedia) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  /* Seit dem 23.12.2026 auch die Bloecke, die nicht in einer
     .kopfzeile stehen: der Kopf der Leistungsseiten und die drei
     Zweispalter auf /barrierefreiheit/. Nicht dabei sind das
     Berichtsfenster (es hat seine eigene Bewegung) und die Halte auf
     Bogen und Spur (die steuert js/weg.js). */
  var ziele = document.querySelectorAll(
    '.kopfzeile .augenbraue, .kopfzeile h2, .kopfzeile p,' +
    '.kachel__wort, .frage__kopf,' +
    '.dienstkopf .augenbraue, .dienstkopf__titel, .dienstkopf__lead,' +
    '.paar__wort .augenbraue, .paar__wort h2, .paar__wort > p,' +
    '.pruefpaar__wort .augenbraue, .pruefpaar__wort h2, .pruefpaar__wort > p,' +
    '.wortpaar__kopf .augenbraue, .wortpaar__kopf h2, .wortpaar__text > p');
  if (!ziele.length) return;

  document.documentElement.classList.add('js-auftritt');

  var warten = [];
  Array.prototype.forEach.call(ziele, function (e) {
    e.classList.add('auftritt');
    warten.push(e);
  });

  var wartet = false, takt = null, notbremse = null;

  function fertig() {
    removeEventListener('scroll', anstossen);
    removeEventListener('resize', anstossen);
    if (takt) { clearInterval(takt); takt = null; }
    if (notbremse) { clearTimeout(notbremse); notbremse = null; }
  }

  function nachsehen() {
    wartet = false;
    var rand = window.innerHeight * 0.88;
    for (var i = warten.length - 1; i >= 0; i--) {
      // Oberkante im Fenster oder schon darüber: Auftritt.
      if (warten[i].getBoundingClientRect().top < rand) {
        warten[i].classList.add('auftritt--da');
        warten.splice(i, 1);
      }
    }
    if (!warten.length) fertig();
  }

  function anstossen() {
    if (wartet) return;
    wartet = true;
    requestAnimationFrame(nachsehen);
  }

  addEventListener('scroll', anstossen, { passive: true });
  addEventListener('resize', anstossen, { passive: true });

  // Zweiter Weg, unabhängig vom Takt der Bilder: alle halbe Sekunde
  // nachsehen. requestAnimationFrame wird in Hintergrund-Tabs und in
  // manchen Umgebungen ausgebremst; ein Timer nicht. Kostet nichts -
  // die Liste schrumpft mit jedem Auftritt, und ist sie leer, hört
  // alles auf.
  takt = setInterval(nachsehen, 500);

  // Notbremse. Was nach zwölf Sekunden noch unsichtbar ist, wird es
  // sofort - gleich, wo es steht und warum es übersehen wurde. Lieber
  // ein Text, der ohne Effekt auftaucht, als einer, den niemand je zu
  // sehen bekommt. Zwei Anläufe am 22.12.2026 sind genau daran
  // gescheitert.
  notbremse = setTimeout(function () {
    warten.forEach(function (e) { e.classList.add('auftritt--da'); });
    warten.length = 0;
    fertig();
  }, 12000);

  // Was beim Laden schon im Bild steht, taucht sofort auf - sonst
  // blitzte die halbe Seite einmal auf.
  nachsehen();
})();
