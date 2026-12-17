/* Licht, das dem Zeiger folgt – im Kopfbereich, nach der Webflow-Vorlage.

   Drei Bedingungen, unter denen es gar nicht erst anspringt:

   - `prefers-reduced-motion`. Ein Fleck, der jeder Mausbewegung folgt, ist
     Bewegung, auch wenn nichts von allein läuft.
   - Kein echter Zeiger (`hover: hover and pointer: fine`). Auf dem Handy
     bliebe das Licht dort stehen, wo zuletzt getippt wurde – ein heller
     Fleck ohne Grund.
   - Kein JavaScript. Die Ebene steht im CSS auf opacity 0 und wird erst
     hier freigeschaltet.

   Gesetzt werden zwei CSS-Variablen, gezeichnet wird im Stylesheet. So
   fasst das Skript keine Farben an, und der Kontrast bleibt dort, wo er
   nachgemessen wurde. Gebremst über requestAnimationFrame: pointermove
   feuert sonst öfter, als der Bildschirm zeichnen kann. */
(function () {
  var tafel = document.querySelector('.hero__tafel');
  if (!tafel || !window.matchMedia) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  if (!matchMedia('(hover: hover) and (pointer: fine)').matches) return;

  var x = '50%', y = '38%', wartet = false;

  function setzen() {
    wartet = false;
    tafel.style.setProperty('--maus-x', x);
    tafel.style.setProperty('--maus-y', y);
  }

  tafel.addEventListener('pointermove', function (e) {
    var r = tafel.getBoundingClientRect();
    x = ((e.clientX - r.left) / r.width * 100).toFixed(1) + '%';
    y = ((e.clientY - r.top) / r.height * 100).toFixed(1) + '%';
    if (!wartet) { wartet = true; requestAnimationFrame(setzen); }
  }, { passive: true });

  // Verlässt der Zeiger die Tafel, geht das Licht aus, statt an der
  // letzten Stelle kleben zu bleiben.
  tafel.addEventListener('pointerleave', function () {
    tafel.classList.remove('hero__tafel--leuchtet');
  });
  tafel.addEventListener('pointerenter', function () {
    tafel.classList.add('hero__tafel--leuchtet');
  });

  setzen();
})();

