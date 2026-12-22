/* Das wandernde Licht über den Leistungskacheln.

   Ein weicher Kreis folgt dem Zeiger über das ganze Raster. Gezeichnet
   wird er im Stylesheet; hier wird nur die Mitte gesetzt – und zwar je
   Kachel einzeln, in Pixeln und relativ zu dieser Kachel. Die Werte
   dürfen dabei außerhalb der Kachel liegen: Dann ist von dem Kreis dort
   nur der Rand zu sehen, und er läuft über die Fugen hinweg weiter,
   statt in jeder Kachel neu anzufangen. Genau das macht aus sechs
   Kreisen einen.

   Drei Bedingungen, unter denen es gar nicht erst anspringt – dieselben
   wie beim Licht im Kopfbereich:

   - `prefers-reduced-motion`. Ein Fleck, der jeder Mausbewegung folgt,
     ist Bewegung, auch wenn nichts von allein läuft.
   - Kein echter Zeiger (`hover: hover and pointer: fine`). Auf dem Handy
     bliebe das Licht dort stehen, wo zuletzt getippt wurde.
   - Kein JavaScript. Die Lage steht im CSS auf opacity 0.

   Gebremst über requestAnimationFrame: pointermove feuert öfter, als der
   Bildschirm zeichnen kann. Die Maße der Kacheln werden dabei nicht bei
   jeder Bewegung neu gelesen, sondern einmal beim Eintreten und danach
   nur bei resize – getBoundingClientRect in der Bewegungsschleife
   zwingt den Browser sonst sechsmal je Bild zum Nachrechnen.

   Ohne dieses Skript bleibt alles lesbar: Die Kacheln stehen da, wie sie
   sind. Das Licht sagt, wo der Zeiger ist – nicht, was auf der Kachel
   steht. */
(function () {
  var wand = document.querySelector('.kachelwand');
  if (!wand || !window.matchMedia) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  if (!matchMedia('(hover: hover) and (pointer: fine)').matches) return;

  var kacheln = Array.prototype.slice.call(wand.querySelectorAll('.kachel'));
  if (!kacheln.length) return;

  var masse = [], x = 0, y = 0, wartet = false;

  function messen() {
    masse = kacheln.map(function (k) { return k.getBoundingClientRect(); });
  }

  function setzen() {
    wartet = false;
    for (var i = 0; i < kacheln.length; i++) {
      var r = masse[i];
      if (!r) continue;
      kacheln[i].style.setProperty('--mx', Math.round(x - r.left) + 'px');
      kacheln[i].style.setProperty('--my', Math.round(y - r.top) + 'px');
    }
  }

  wand.addEventListener('pointermove', function (e) {
    x = e.clientX; y = e.clientY;
    if (!wartet) { wartet = true; requestAnimationFrame(setzen); }
  }, { passive: true });

  wand.addEventListener('pointerenter', function () {
    messen();
    wand.classList.add('kachelwand--leuchtet');
  });

  // Verlässt der Zeiger das Raster, geht das Licht aus, statt an der
  // letzten Stelle kleben zu bleiben.
  wand.addEventListener('pointerleave', function () {
    wand.classList.remove('kachelwand--leuchtet');
  });

  addEventListener('resize', messen);
  addEventListener('scroll', messen, { passive: true });
})();
