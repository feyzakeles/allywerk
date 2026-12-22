/* Die Leistungen als Bühne: Der Abschnitt bleibt stehen, die sechs
   Kacheln ziehen durch.

   **Der Ruhezustand ist das Raster.** Im Stylesheet stehen die sechs
   Kacheln als 3×2-Raster, so wie bisher. Erst dieses Skript setzt
   `js-buehne` auf <html>, und erst dann wird aus dem Raster eine
   Bühne, auf der immer nur eine Kachel steht. Ohne Skript, bei
   prefers-reduced-motion, unter 64 rem Breite und bei eingeschalteter
   Ruhe bleibt das Raster - sechs lesbare Kacheln, alle sechs Verweise
   erreichbar. Eine Bühne, auf der nichts erscheint, wäre der
   schlimmste denkbare Fehler.

   **Unter 64 rem gar nicht erst.** Sechs festgeklebte Bildschirme auf
   375 px Breite sind kein Erzählen, sondern ein Hindernis: Man kann
   nicht überfliegen, nicht zurückspringen, und der Daumen scrollt
   viermal für das, was vorher ein Blick war. Dort bleibt das Raster.

   **Es zählt die Lage, nicht ein Ereignis** - dieselbe Technik wie bei
   js/auftritt.js und beim Zähler der fünf Schritte. Ein
   IntersectionObserver meldet nur Zustandswechsel und kann bei einem
   Schwung am Rad eine ganze Kachel überspringen; hier wird bei jedem
   Bild nachgerechnet, wie weit die Bühne durchlaufen ist.

   **Die Tastatur bestimmt mit.** Fünf der sechs Verweise sind
   unsichtbar, aber sie bleiben im Tabulatorlauf - pointer-events:none
   hält nur die Maus ab. Wandert der Fokus auf eine verdeckte Kachel,
   springt die Seite an deren Stelle auf der Bühne, damit Bild und
   Scrollstand nicht auseinanderlaufen. Sonst hätte man einen
   Fokusrahmen um etwas, das man nicht sieht. */
(function () {
  if (!window.matchMedia) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  var buehne = document.querySelector('.buehne');
  var fenster = document.querySelector('.buehne__fenster');
  if (!buehne || !fenster) return;

  var kacheln = [].slice.call(buehne.querySelectorAll('.kachel'));
  var balken = buehne.querySelector('.buehne__balken');
  var nummer = buehne.querySelector('.buehne__nr');
  var n = kacheln.length;
  if (n < 2) return;

  var wurzel = document.documentElement;
  var gross = matchMedia('(min-width: 64rem)');
  var wartet = false, laeuft = false, stand = -1;

  // Wie weit die Buehne wandert, bis die letzte Kachel steht: ihre
  // Hoehe abzueglich des Fensters, das darin stehen bleibt.
  function reise() {
    return Math.max(1, buehne.offsetHeight - window.innerHeight);
  }

  function zeigen(i, teil) {
    if (i !== stand) {
      for (var k = 0; k < n; k++) {
        kacheln[k].classList.toggle('kachel--da', k === i);
        kacheln[k].classList.toggle('kachel--weg', k < i);
      }
      if (nummer) nummer.textContent = i < 9 ? '0' + (i + 1) : String(i + 1);
      stand = i;
    }
    if (balken) balken.style.scale = teil + ' 1';
  }

  function nachsehen() {
    wartet = false;
    if (!laeuft) return;
    var oben = -buehne.getBoundingClientRect().top;
    var teil = Math.min(1, Math.max(0, oben / reise()));
    zeigen(Math.round(teil * (n - 1)), teil);
  }

  function anstossen() {
    if (wartet) return;
    wartet = true;
    requestAnimationFrame(nachsehen);
  }

  // Der Fokus wandert auf eine verdeckte Kachel: Die Seite springt an
  // deren Stelle. Ohne Sanftlauf - ein sanfter Lauf und die Nachschau
  // bei jedem Bild wuerden sich gegenseitig verschieben.
  function amFokus(e) {
    if (!laeuft) return;
    var el = e.target, li = null;
    while (el && el !== buehne) {
      if (el.classList && el.classList.contains('kachel')) { li = el; break; }
      el = el.parentNode;
    }
    if (!li) return;
    var i = kacheln.indexOf(li);
    if (i < 0 || i === stand) return;
    var start = window.scrollY + buehne.getBoundingClientRect().top;
    var vorher = wurzel.style.scrollBehavior;
    wurzel.style.scrollBehavior = 'auto';
    window.scrollTo(0, start + reise() * (i / (n - 1)));
    wurzel.style.scrollBehavior = vorher;
    nachsehen();
  }

  function an() {
    if (laeuft) return;
    laeuft = true;
    wurzel.classList.add('js-buehne');
    addEventListener('scroll', anstossen, { passive: true });
    addEventListener('resize', anstossen, { passive: true });
    buehne.addEventListener('focusin', amFokus);
    stand = -1;
    nachsehen();
  }

  function aus() {
    if (!laeuft) return;
    laeuft = false;
    removeEventListener('scroll', anstossen);
    removeEventListener('resize', anstossen);
    buehne.removeEventListener('focusin', amFokus);
    wurzel.classList.remove('js-buehne');
    // Aufraeumen, sonst bliebe im Raster eine Kachel als "weg"
    // markiert, falls spaeter wieder ein Stil daran haengt.
    for (var k = 0; k < n; k++) {
      kacheln[k].classList.remove('kachel--da', 'kachel--weg');
    }
    if (balken) balken.style.scale = '';
    stand = -1;
  }

  function pruefen() {
    if (gross.matches && !wurzel.classList.contains('ruhe')) an();
    else aus();
  }

  if (gross.addEventListener) gross.addEventListener('change', pruefen);
  else if (gross.addListener) gross.addListener(pruefen);

  // Die Ruhe-Schaltung sitzt auf <html>; wer sie mitten im Besuch
  // einschaltet, soll sofort das Raster bekommen.
  if (window.MutationObserver) {
    new MutationObserver(pruefen).observe(wurzel,
      { attributes: true, attributeFilter: ['class'] });
  }

  pruefen();
})();
