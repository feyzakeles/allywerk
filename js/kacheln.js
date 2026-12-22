/* Die wandernde Negativmaske über den Leistungskacheln.

   Ein Kreis folgt dem Zeiger über das ganze Raster, und was darunter
   liegt, kehrt sich um. Gezeichnet wird er im Stylesheet
   (mix-blend-mode: difference); hier wird nur die Mitte gesetzt – und zwar je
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
   Bildschirm zeichnen kann.

   Die Maße der Kacheln werden nicht bei jeder Bewegung neu gelesen –
   getBoundingClientRect zwänge den Browser sonst sechsmal je Bild zum
   Nachrechnen. Scrollen und Größenänderung setzen nur ein Fähnchen;
   gemessen wird erst im nächsten Bild, und nur wenn der Zeiger
   überhaupt im Raster ist. So liegt im Scroll-Handler keine einzige
   Layout-Abfrage.

   Ohne dieses Skript bleibt alles lesbar: Die Kacheln stehen da, wie sie
   sind. Die Maske sagt, wo der Zeiger ist – nicht, was auf der Kachel
   steht. */
(function () {
  var wand = document.querySelector('.kachelwand');
  if (!wand || !window.matchMedia) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  if (!matchMedia('(hover: hover) and (pointer: fine)').matches) return;

  var kacheln = Array.prototype.slice.call(wand.querySelectorAll('.kachel'));
  if (!kacheln.length) return;

  var masse = [], x = 0, y = 0, wartet = false, veraltet = true;

  function messen() {
    masse = kacheln.map(function (k) { return k.getBoundingClientRect(); });
    veraltet = false;
  }

  function setzen() {
    wartet = false;
    if (veraltet) messen();
    for (var i = 0; i < kacheln.length; i++) {
      var r = masse[i];
      if (!r) continue;
      kacheln[i].style.setProperty('--mx', Math.round(x - r.left) + 'px');
      kacheln[i].style.setProperty('--my', Math.round(y - r.top) + 'px');
    }
  }

  function anstossen() {
    if (!wartet) { wartet = true; requestAnimationFrame(setzen); }
  }

  wand.addEventListener('pointermove', function (e) {
    x = e.clientX; y = e.clientY;
    anstossen();
  }, { passive: true });

  wand.addEventListener('pointerenter', function () {
    veraltet = true;
    wand.classList.add('kachelwand--leuchtet');
  });

  // Verlässt der Zeiger das Raster, geht die Maske aus, statt an der
  // letzten Stelle kleben zu bleiben.
  wand.addEventListener('pointerleave', function () {
    wand.classList.remove('kachelwand--leuchtet');
  });

  // Nur ein Fähnchen, keine Layout-Abfrage: gemessen wird im nächsten
  // Bild, und nur solange der Zeiger im Raster ist.
  function veralten() { veraltet = true; }
  addEventListener('resize', veralten, { passive: true });
  addEventListener('scroll', veralten, { passive: true });
})();
