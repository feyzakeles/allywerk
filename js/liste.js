/* Die Leistungsliste auf der Startseite.

   Im HTML sind die acht Zeilen offene Überschriften mit einem Absatz
   darunter – ohne JavaScript steht alles da, lesbar und verlinkt. Erst
   hier wird aus jedem Kopf ein echter <button> und die Fächer klappen
   zu. Ein Knopf, der ohne Skript nichts tut, wäre schlimmer als keiner.

   Ein echtes <button> statt eines Elements mit role="button": nur so
   stimmen Tastatur (Leertaste!) und Screenreader-Ausgabe von allein.

   AUFKLAPPEN NUR AUF ANWEISUNG. Eine frühere Fassung klappte auch beim
   Überfahren mit der Maus und beim Fokus auf. Das war der Grund für das
   unruhige Scrollen: Beim Scrollen wandern die Zeilen unter dem
   stehenden Mauszeiger durch, jede klappt dabei auf und die darüber
   wieder zu – und jedes Mal ändert sich die Höhe der Liste unter dem
   Finger. Jetzt öffnet nur noch ein Klick oder Enter/Leertaste.

   Beim Scrollen passiert nur noch eines: Zeilen, die ins Bild kommen,
   blenden sich ein. Das läuft über opacity und translate – beides
   ändert die Höhe nicht, also kann auch nichts springen. */
(function () {
  var liste = document.querySelector('.leistungsliste');
  if (!liste) return;

  var reihen = Array.prototype.slice.call(liste.querySelectorAll('.reihe'));
  if (!reihen.length) return;

  var ruhig = window.matchMedia
    && matchMedia('(prefers-reduced-motion: reduce)').matches;

  var offen = null;

  document.documentElement.classList.add('js-liste');

  reihen.forEach(function (reihe) {
    var kopf = reihe.querySelector('.reihe__kopf');
    var fach = reihe.querySelector('.reihe__fach');
    if (!kopf || !fach || !fach.id) return;

    var knopf = document.createElement('button');
    knopf.type = 'button';
    knopf.className = 'reihe__knopf';
    knopf.setAttribute('aria-expanded', 'false');
    knopf.setAttribute('aria-controls', fach.id);
    while (kopf.firstChild) knopf.appendChild(kopf.firstChild);
    kopf.appendChild(knopf);

    reihe.knopf = knopf;
    reihe.fach = fach;

    // Enter und Leertaste macht der Browser am <button> von allein.
    knopf.addEventListener('click', function () {
      if (offen === reihe) zu();
      else auf(reihe);
    });
  });

  /* Eine Zeile aufklappen. Wenn dabei eine andere zugeht, die weiter
     oben steht, rutscht alles darunter nach oben – die eben angeklickte
     Zeile wandert unter dem Mauszeiger weg.

     Dagegen: Die obere Zeile geht ohne Übergang zu, und im selben Bild
     wird der Scrollstand um genau ihre Höhe nachgezogen. Sichtbar
     bewegt sich dann nichts, obwohl das Dokument kürzer geworden ist.
     Geht nur ohne Übergang: Eine Höhe, die sich über 320 ms ändert,
     lässt sich nicht mit einem einzigen Sprung ausgleichen. */
  function auf(reihe) {
    if (offen) {
      var vorher = offen;
      var oberhalb = vorher.getBoundingClientRect().bottom
                   <= reihe.getBoundingClientRect().top;
      var hoehe = oberhalb ? vorher.fach.getBoundingClientRect().height : 0;

      if (hoehe > 1) {
        vorher.classList.add('reihe--ohne-fahrt');
        schliessen(vorher);
        vorher.getBoundingClientRect();             // Umbruch erzwingen
        window.scrollBy(0, -hoehe);
        vorher.classList.remove('reihe--ohne-fahrt');
      } else {
        schliessen(vorher);
      }
    }
    reihe.classList.add('reihe--auf');
    reihe.knopf.setAttribute('aria-expanded', 'true');
    offen = reihe;
  }

  function schliessen(reihe) {
    reihe.classList.remove('reihe--auf');
    reihe.knopf.setAttribute('aria-expanded', 'false');
  }

  function zu() {
    if (!offen) return;
    schliessen(offen);
    offen = null;
  }

  // Esc schließt. Der Fokus darf nicht im zugeklappten Fach hängen.
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape' || !offen) return;
    var war = offen;
    zu();
    if (war.contains(document.activeElement)) war.knopf.focus({ preventScroll: true });
  });

  /* Einblenden beim Scrollen. Nur opacity und translate – kein Element
     ändert dadurch seine Höhe, die Scrollposition bleibt stehen.

     Der Ruhezustand wird hier gesetzt, nicht im Stylesheet: Gäbe es
     keinen IntersectionObserver, bliebe die Liste sonst für immer
     unsichtbar. Wer Bewegung abbestellt hat, bekommt sie gleich
     sichtbar. */
  if (ruhig || !('IntersectionObserver' in window)) return;

  reihen.forEach(function (r) { r.classList.add('reihe--ruht'); });

  var beobachter = new IntersectionObserver(function (eintraege) {
    eintraege.forEach(function (e) {
      if (!e.isIntersecting) return;
      e.target.classList.remove('reihe--ruht');
      beobachter.unobserve(e.target);               // einmal reicht
    });
  }, { threshold: 0.2, rootMargin: '0px 0px -8% 0px' });

  reihen.forEach(function (r) { beobachter.observe(r); });
})();
