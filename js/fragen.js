/* Das Akkordeon bei den Fragen auf der Startseite.

   Ohne dieses Skript steht jede Antwort offen da: eine Überschrift, ein
   Text. Erst hier wird aus der Überschrift ein Knopf, und erst hier
   klappen die Antworten zu. Deshalb steht im HTML kein <button> – einer,
   der ohne Skript nichts tut, wäre schlimmer als keiner.

   Die Überschrift bleibt eine Überschrift: Der Knopf wird *in* die h3
   gesetzt, nicht an ihre Stelle. Sonst verschwänden acht Sprungmarken
   aus der Überschriftenliste, mit der Screenreader-Nutzer eine Seite
   überfliegen.

   Es ist immer nur eine Frage offen (Wunsch vom 24.12.2026). Vorher
   klappte jede für sich – aus gutem Grund: Schließt sich beim Öffnen die
   vorige, wandert der Boden unter dem Finger, und genau darüber kam
   damals eine Beschwerde.

   Deshalb fällt die vorige hier *ohne Bewegung* zu, und der Sprung wird
   im selben Schritt weggerechnet: Die angeklickte Überschrift steht
   hinterher wieder auf demselben Pixel wie vorher. Mit Bewegung ginge
   das nicht – dann wanderte der Boden über die ganze Animation, und ein
   einzelner Ausgleich träfe nichts.

   `behavior:'instant'` ist nötig, weil `html` im Stylesheet
   `scroll-behavior:smooth` trägt: Ohne das würde der Ausgleich selbst
   animiert und man sähe genau den Sprung, den er verhindern soll.

   Die Bewegung macht das Stylesheet über grid-template-rows: 0fr → 1fr.
   Bei prefers-reduced-motion fällt sie ganz weg (globale Regel in
   stil.css); zu sehen ist dann ein sofortiger Wechsel, kein Sprung in
   der Seitenhöhe, weil sich an der Reihenfolge nichts ändert. */
(function () {
  var fragen = Array.prototype.slice.call(document.querySelectorAll('.frage'));
  if (!fragen.length) return;

  document.documentElement.classList.add('js-fragen');

  // Klasse und aria-expanded gehoeren zusammen: Faende sich irgendwo ein
  // Weg, nur eines von beiden zu setzen, loege die Ansage.
  function setzen(frage, offen) {
    var knopf = frage.querySelector('.frage__knopf');
    frage.classList.toggle('frage--auf', offen);
    if (knopf) knopf.setAttribute('aria-expanded', offen ? 'true' : 'false');
  }

  fragen.forEach(function (frage) {
    var kopf = frage.querySelector('.frage__kopf');
    var fach = frage.querySelector('.frage__fach');
    if (!kopf || !fach) return;

    var knopf = document.createElement('button');
    knopf.type = 'button';
    knopf.className = 'frage__knopf';
    knopf.setAttribute('aria-expanded', 'false');
    knopf.setAttribute('aria-controls', fach.id);

    // Der Text der Überschrift wandert in den Knopf, dahinter das
    // Zeichen. aria-hidden, weil aria-expanded dasselbe schon sagt.
    var wort = document.createElement('span');
    wort.className = 'frage__wort';
    while (kopf.firstChild) wort.appendChild(kopf.firstChild);
    knopf.appendChild(wort);

    var zeichen = document.createElement('span');
    zeichen.className = 'frage__zeichen';
    zeichen.setAttribute('aria-hidden', 'true');
    zeichen.innerHTML = '<svg viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></svg>';
    knopf.appendChild(zeichen);

    kopf.appendChild(knopf);

    // Der Panel-Bereich bekommt erst jetzt seine Rolle: Ohne Skript
    // steht dort kein aufklappbarer Bereich, sondern nur ein Absatz.
    fach.setAttribute('role', 'region');
    fach.setAttribute('aria-labelledby', kopf.id);

    knopf.addEventListener('click', function () {
      if (frage.classList.contains('frage--auf')) { setzen(frage, false); return; }

      var vorher = kopf.getBoundingClientRect().top;

      // Die offenen anderen fallen ohne Bewegung zu.
      var zu = fragen.filter(function (f) {
        return f !== frage && f.classList.contains('frage--auf');
      });
      zu.forEach(function (f) { f.classList.add('frage--sofort'); });
      zu.forEach(function (f) { setzen(f, false); });

      // Eine Messung erzwingt den Umbruch: Der Sprung muss jetzt
      // passieren, nicht erst im naechsten Bild - sonst waere unten
      // nichts auszugleichen.
      void document.body.offsetHeight;

      var weg = kopf.getBoundingClientRect().top - vorher;
      if (weg) {
        try { window.scrollBy({ top: weg, behavior: 'instant' }); }
        catch (e) { window.scrollBy(0, weg); }
      }

      // Erst im naechsten Bild wieder freigeben, sonst animiert der
      // Browser das Zuklappen doch noch nach.
      requestAnimationFrame(function () {
        zu.forEach(function (f) { f.classList.remove('frage--sofort'); });
      });

      setzen(frage, true);
    });
  });
})();
