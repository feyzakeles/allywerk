/* Das Akkordeon bei den Fragen auf der Startseite.

   Ohne dieses Skript steht jede Antwort offen da: eine Überschrift, ein
   Text. Erst hier wird aus der Überschrift ein Knopf, und erst hier
   klappen die Antworten zu. Deshalb steht im HTML kein <button> – einer,
   der ohne Skript nichts tut, wäre schlimmer als keiner.

   Die Überschrift bleibt eine Überschrift: Der Knopf wird *in* die h3
   gesetzt, nicht an ihre Stelle. Sonst verschwänden acht Sprungmarken
   aus der Überschriftenliste, mit der Screenreader-Nutzer eine Seite
   überfliegen.

   Jede Frage klappt für sich. Es wäre leicht, beim Öffnen die vorige zu
   schließen – aber dann wandert der Boden unter dem Finger, und genau
   darüber kam schon einmal eine Beschwerde. Hier bewegt sich nur, was
   man selbst angefasst hat.

   Die Bewegung macht das Stylesheet über grid-template-rows: 0fr → 1fr.
   Bei prefers-reduced-motion fällt sie ganz weg (globale Regel in
   stil.css); zu sehen ist dann ein sofortiger Wechsel, kein Sprung in
   der Seitenhöhe, weil sich an der Reihenfolge nichts ändert. */
(function () {
  var fragen = Array.prototype.slice.call(document.querySelectorAll('.frage'));
  if (!fragen.length) return;

  document.documentElement.classList.add('js-fragen');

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
      var offen = frage.classList.toggle('frage--auf');
      knopf.setAttribute('aria-expanded', offen ? 'true' : 'false');
    });
  });
})();
