/* Die Leistungsliste auf der Startseite.

   Im HTML sind die acht Zeilen offene Überschriften mit einem Absatz
   darunter – ohne JavaScript steht alles da, lesbar und verlinkt. Erst
   hier wird aus jedem Kopf ein echter <button> und die Fächer klappen
   zu. Ein Knopf, der ohne Skript nichts tut, wäre schlimmer als keiner.

   Ein echtes <button> statt eines Elements mit role="button": nur so
   stimmen Tastatur (Leertaste!) und Screenreader-Ausgabe von allein.

   Drei Wege hinein, wie gewünscht:

   - Klick oder Enter/Leertaste: klappt auf und hält fest.
   - Tastatur-Fokus: klappt auf.
   - Überfahren mit der Maus: klappt auf, schließt beim Weggehen wieder –
     aber nur, wenn die Zeile nicht vorher angeklickt wurde. Sonst
     risse die Maus eine Zeile wieder zu, die jemand bewusst geöffnet
     hat. Nur auf Geräten mit echtem Zeiger; auf dem Handy bliebe eine
     Zeile sonst offen stehen, weil der Finger nie „weggeht".

   Esc schließt. Das ist nicht Zierde: Nach WCAG 1.4.13 muss
   Eingeblendetes wegzubekommen sein, ohne den Zeiger zu bewegen. */
(function () {
  var liste = document.querySelector('.leistungsliste');
  if (!liste) return;

  var reihen = Array.prototype.slice.call(liste.querySelectorAll('.reihe'));
  if (!reihen.length) return;

  var zeiger = window.matchMedia
    && matchMedia('(hover: hover) and (pointer: fine)').matches;

  var offen = null;        // die aufgeklappte Zeile
  var festgehalten = null; // per Klick geöffnet – die Maus lässt sie zu

  document.documentElement.classList.add('js-liste');

  reihen.forEach(function (reihe) {
    var kopf = reihe.querySelector('.reihe__kopf');
    var fach = reihe.querySelector('.reihe__fach');
    if (!kopf || !fach || !fach.id) return;

    // Den Inhalt des Kopfes in einen Knopf umziehen.
    var knopf = document.createElement('button');
    knopf.type = 'button';
    knopf.className = 'reihe__knopf';
    knopf.setAttribute('aria-expanded', 'false');
    knopf.setAttribute('aria-controls', fach.id);
    while (kopf.firstChild) knopf.appendChild(kopf.firstChild);
    kopf.appendChild(knopf);
    reihe.knopf = knopf;

    knopf.addEventListener('click', function () {
      if (offen === reihe) { zu(); return; }
      auf(reihe);
      festgehalten = reihe;
    });

    knopf.addEventListener('focus', function () {
      if (offen !== reihe) auf(reihe);
    });

    if (zeiger) {
      reihe.addEventListener('pointerenter', function () {
        if (offen !== reihe) auf(reihe);
      });
      reihe.addEventListener('pointerleave', function () {
        if (offen === reihe && festgehalten !== reihe) zu();
      });
    }
  });

  function auf(reihe) {
    if (offen) schliessen(offen);
    reihe.classList.add('reihe--auf');
    reihe.knopf.setAttribute('aria-expanded', 'true');
    offen = reihe;
  }

  function schliessen(reihe) {
    reihe.classList.remove('reihe--auf');
    reihe.knopf.setAttribute('aria-expanded', 'false');
    if (festgehalten === reihe) festgehalten = null;
  }

  function zu() {
    if (!offen) return;
    schliessen(offen);
    offen = null;
  }

  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape' || !offen) return;
    var war = offen;
    zu();
    // Der Fokus darf nicht im zugeklappten Fach hängenbleiben.
    if (war.contains(document.activeElement)) war.knopf.focus({ preventScroll: true });
  });
})();
