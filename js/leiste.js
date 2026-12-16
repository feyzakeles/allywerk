/* Die klebende Leiste bei den fünf Schritten.
   Links bleibt die Überschrift stehen, rechts laufen die Schritte durch,
   und der Zähler links zählt mit. Vorbild: agentur-pacemaker.de.

   Eine Sache aus der Vorlage ist mit Absicht nicht übernommen: Dort werden
   die gerade nicht aktiven Punkte auf etwa 45 % Deckkraft abgeblendet. Bei
   unserem Fließtext (6,3:1) fiele der Kontrast damit auf rund 2,5:1 und
   verfehlte WCAG 1.4.3. Hier bleibt jeder Schritt voll lesbar; markiert
   wird über Rahmen, Balken und die Ziffer – also nicht über Farbe allein
   (WCAG 1.4.1).

   Gezählt wird mit Scroll und requestAnimationFrame statt mit einem
   IntersectionObserver: dasselbe Muster wie die Bereichsmarkierung in
   navigation.js, und es kann nicht passieren, dass ein kurzer Schritt
   durch ein schmales Beobachtungsband rutscht, ohne bemerkt zu werden.

   Ohne dieses Skript bleibt alles lesbar: Die Schritte stehen untereinander,
   nichts ist abgeblendet, und der Zähler bleibt versteckt, statt auf 01 zu
   stehen und etwas Falsches zu behaupten. */
(function () {
  var liste = document.querySelector('.ablauf--leiste');
  var zaehler = document.getElementById('zaehler');
  if (!liste || !zaehler) return;

  var schritte = Array.prototype.slice.call(liste.children);
  var ist = zaehler.querySelector('.zaehler__ist');
  if (!schritte.length || !ist) return;

  document.documentElement.classList.add('js-leiste');
  zaehler.hidden = false;

  var aktiv = -1;
  var wartet = false;

  function setzen(i) {
    if (i === aktiv) return;
    aktiv = i;
    schritte.forEach(function (li, n) {
      li.classList.toggle('schritt--an', n === i);
    });
    ist.textContent = ('0' + (i + 1)).slice(-2);
  }

  function aktualisieren() {
    wartet = false;
    // Die Linie liegt bei der halben Fensterhöhe. Aktiv ist der Schritt,
    // der sie gerade überdeckt. Nur „letzter, dessen Anfang vorbei ist"
    // zu nehmen, zählte beim ersten Blick auf den Abschnitt schon zwei
    // oder drei mit – die stehen dann zwar oben, sind aber noch nicht dran.
    var linie = window.innerHeight * 0.5;
    var treffer = -1;
    schritte.forEach(function (li, n) {
      var r = li.getBoundingClientRect();
      if (r.top <= linie && r.bottom > linie) treffer = n;
    });
    if (treffer < 0) {
      // In der Lücke zwischen zwei Karten: der zuletzt passierte Schritt.
      schritte.forEach(function (li, n) {
        if (li.getBoundingClientRect().bottom <= linie) treffer = n;
      });
    }
    setzen(treffer < 0 ? 0 : treffer);
  }

  function anstossen() {
    if (wartet) return;
    wartet = true;
    requestAnimationFrame(aktualisieren);
  }

  addEventListener('scroll', anstossen, { passive: true });
  addEventListener('resize', anstossen);
  aktualisieren();
})();
