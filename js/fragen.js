/* Das Akkordeon bei den Fragen auf der Startseite.

   Ohne dieses Skript steht jede Antwort offen da: eine Überschrift, ein
   Text. Erst hier wird aus der Überschrift ein Knopf, und erst hier
   klappen die Antworten zu. Deshalb steht im HTML kein <button> – einer,
   der ohne Skript nichts tut, wäre schlimmer als keiner.

   Die Überschrift bleibt eine Überschrift: Der Knopf wird *in* die h3
   gesetzt, nicht an ihre Stelle. Sonst verschwänden acht Sprungmarken
   aus der Überschriftenliste, mit der Screenreader-Nutzer eine Seite
   überfliegen.

   Es ist immer nur eine Frage offen (Wunsch vom 24.12.2026). Die vorige
   klappt dabei ganz normal zu, mit derselben Bewegung wie beim Öffnen.

   **Hier wird nicht gescrollt.** Der erste Versuch tat genau das: Wenn
   oberhalb der angeklickten Frage eine Antwort zuklappt, rutscht alles
   darunter hoch – also hielt das Skript die angeklickte Überschrift fest,
   indem es die Seite um dieselbe Strecke mitscrollte. Auf dem Papier
   stand die Überschrift danach auf 0,1 px genau still. In der Hand fühlte
   es sich an, als scrolle die Seite von allein (gemeldet am 24.12.2026),
   denn alles oberhalb wandert dabei sichtbar nach unten.

   Beides zugleich geht nicht: Schrumpft oberhalb etwas, muss sich
   entweder der Inhalt verschieben oder der Scrollstand. Die Wahl fiel auf
   den Inhalt – eine Bewegung, die man selbst ausgelöst hat, überrascht
   weniger als eine, die die Seite ohne Zutun macht. Deshalb klappt die
   vorige *animiert* zu statt hart: Der Boden gleitet, er springt nicht.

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

      // Die offene andere klappt zu, die angeklickte auf. Kein Scrollen -
      // siehe oben.
      fragen.forEach(function (f) {
        if (f !== frage && f.classList.contains('frage--auf')) setzen(f, false);
      });
      setzen(frage, true);
    });
  });
})();
