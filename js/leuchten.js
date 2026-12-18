/* Die Negativmaske, die dem Zeiger folgt. Ein Kreis, unter dem sich
   die Farben umkehren: heller Text wird dunkel, dunkler Grund hell.
   Vorbild ist der "Negative Mask Effect", den Feyza am 18.12.2026 als
   Bildschirmaufnahme geschickt hat. Gerechnet wird er im Stylesheet mit
   einer einzigen Zeile (mix-blend-mode:difference); hier wird nur die
   Position gesetzt.

   Drei Bedingungen, unter denen es gar nicht erst anspringt:

   - `prefers-reduced-motion`. Ein Kreis, der jeder Mausbewegung folgt, ist
     Bewegung, auch wenn nichts von allein läuft.
   - Kein echter Zeiger (`hover: hover and pointer: fine`). Auf dem Handy
     bliebe die Maske dort stehen, wo zuletzt getippt wurde – ein
     umgekehrter Fleck ohne Grund.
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

  // Verlässt der Zeiger die Tafel, geht die Maske aus, statt an der
  // letzten Stelle kleben zu bleiben.
  tafel.addEventListener('pointerleave', function () {
    tafel.classList.remove('hero__tafel--leuchtet');
  });
  tafel.addEventListener('pointerenter', function () {
    tafel.classList.add('hero__tafel--leuchtet');
  });

  setzen();
})();


/* Bewegung anhalten.
   Im Kopfbereich wandert das Licht dauerhaft, und WCAG 2.2.2 verlangt
   dafür eine Möglichkeit, es anzuhalten. Auf der Seite soll dafür kein
   Knopf stehen – also liegt er dort, wo schon der Sprunglink liegt:
   außerhalb des Bildes, hervorgeholt von der Tastatur.

   Der Knopf steht mit `hidden` im HTML. Ohne JavaScript gäbe es nichts
   anzuhalten, und wer Bewegung grundsätzlich abbestellt hat, ist über
   prefers-reduced-motion schon bedient – ganz ohne Skript.

   Die Wahl bleibt gespeichert. Wer die Seite anhält, will sie beim
   nächsten Besuch nicht wieder wandern sehen. */
(function () {
  var knopf = document.getElementById('ruhe-knopf');
  var wort  = document.getElementById('ruhe-wort');
  if (!knopf || !wort) return;

  var wurzel = document.documentElement;
  var still = false;
  try { still = localStorage.getItem('allywerk-ruhe') === 'ja'; } catch (e) {}

  function zeigen() {
    wurzel.classList.toggle('ruhe', still);
    // Das Video dazu: display:none beendet in manchen Browsern das
    // Dekodieren nicht, und ein Film, der unsichtbar weiterlaeuft,
    // kostet Strom und erfuellt WCAG 2.2.2 nicht.
    var film = document.querySelector('.hero__video');
    if (film) { if (still) film.pause(); else film.play().catch(function () {}); }
    wort.textContent = still ? 'Bewegung abspielen' : 'Bewegung anhalten';
  }

  zeigen();
  knopf.hidden = false;

  knopf.addEventListener('click', function () {
    still = !still;
    try { localStorage.setItem('allywerk-ruhe', still ? 'ja' : 'nein'); } catch (e) {}
    zeigen();
  });
})();
