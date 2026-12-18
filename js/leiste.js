/* Die klebende Leiste bei den fünf Schritten des Ablaufs. Links bleibt
   die Überschrift stehen, rechts laufen die Schritte durch, und der
   Schritt an der Mittellinie wird markiert. Vorbild:
   agentur-pacemaker.de.

   Beide Abschnitte teilen sich dieses Skript, weil sie sich dieselbe
   Leiste teilen. Unterschiedlich ist nur, was markiert wird – ein
   Rahmen bei den Schritten, die Ziffer bei den Kacheln – und ob es einen
   Zähler daneben gibt.

   Eine Sache aus der Vorlage ist mit Absicht nicht übernommen: Dort werden
   die gerade nicht aktiven Punkte auf etwa 45 % Deckkraft abgeblendet. Bei
   unserem Fließtext (6,3:1) fiele der Kontrast damit auf rund 2,5:1 und
   verfehlte WCAG 1.4.3. Hier bleibt jeder Eintrag voll lesbar; markiert
   wird über Rahmen, Balken und die Ziffer – also nicht über Farbe allein
   (WCAG 1.4.1).

   Gezählt wird mit Scroll und requestAnimationFrame statt mit einem
   IntersectionObserver: dasselbe Muster wie die Bereichsmarkierung in
   navigation.js, und es kann nicht passieren, dass ein kurzer Eintrag
   durch ein schmales Beobachtungsband rutscht, ohne bemerkt zu werden.

   Ohne dieses Skript bleibt alles lesbar: Kacheln und Schritte stehen
   untereinander, nichts ist abgeblendet, nichts ist versteckt, und der
   Zähler bleibt verborgen, statt auf 01 zu stehen und etwas Falsches zu
   behaupten. Die Markierung sagt, wo man ist – nicht, was dort steht. */
(function () {
  // (Liste, Klasse für den aktiven Eintrag, Zähler oder null)
  //
  // Das Kachelraster der Leistungen stand hier bis zum 18.12.2026 mit
  // drin. Seit es drei Kacheln nebeneinander sind, ergibt die
  // Markierung dort keinen Sinn mehr: Auf der Mittellinie liegen immer
  // drei gleichzeitig, und markiert würde die letzte davon - also
  // immer die rechte. Eine Markierung, die etwas Beliebiges behauptet,
  // ist schlechter als keine.
  var leisten = [
    ['.ablauf--leiste', 'schritt--an', 'zaehler']
  ];

  var teile = [];

  leisten.forEach(function (satz) {
    var liste = document.querySelector(satz[0]);
    if (!liste) return;
    var eintraege = Array.prototype.slice.call(liste.children);
    if (!eintraege.length) return;

    var zaehler = satz[2] ? document.getElementById(satz[2]) : null;
    var ist = zaehler ? zaehler.querySelector('.zaehler__ist') : null;
    if (satz[2] && !ist) return;
    if (zaehler) zaehler.hidden = false;

    teile.push({ eintraege: eintraege, klasse: satz[1], ist: ist, aktiv: -1 });
  });

  if (!teile.length) return;
  document.documentElement.classList.add('js-leiste');

  var wartet = false;

  function setzen(teil, i) {
    if (i === teil.aktiv) return;
    teil.aktiv = i;
    teil.eintraege.forEach(function (li, n) {
      li.classList.toggle(teil.klasse, n === i);
    });
    if (teil.ist) teil.ist.textContent = ('0' + (i + 1)).slice(-2);
  }

  function aktualisieren() {
    wartet = false;
    // Die Linie liegt bei der halben Fensterhöhe. Aktiv ist der Eintrag,
    // der sie gerade überdeckt. Nur „letzter, dessen Anfang vorbei ist"
    // zu nehmen, zählte beim ersten Blick auf den Abschnitt schon zwei
    // oder drei mit – die stehen dann zwar oben, sind aber noch nicht dran.
    var linie = window.innerHeight * 0.5;
    teile.forEach(function (teil) {
      var treffer = -1;
      teil.eintraege.forEach(function (li, n) {
        var r = li.getBoundingClientRect();
        if (r.top <= linie && r.bottom > linie) treffer = n;
      });
      if (treffer < 0) {
        // In der Lücke zwischen zwei Kacheln: der zuletzt passierte Eintrag.
        teil.eintraege.forEach(function (li, n) {
          if (li.getBoundingClientRect().bottom <= linie) treffer = n;
        });
      }
      setzen(teil, treffer < 0 ? 0 : treffer);
    });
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
