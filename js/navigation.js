/* Markiert den Navigationspunkt des Bereichs, in dem man gerade ist.
   Das Einzige auf dieser Seite, das JavaScript braucht. Ohne das Skript
   funktionieren die Links weiterhin, nur die Markierung fehlt. */
(function () {
  var links = Array.prototype.slice.call(
    document.querySelectorAll('.kopf nav a[href^="#"]')
  );
  if (!links.length) return;

  var ziele = links.map(function (a) {
    return document.getElementById(a.getAttribute('href').slice(1));
  });
  var kopf = document.querySelector('.kopf');
  var wartet = false;

  function aktualisieren() {
    wartet = false;
    // Die Linie liegt knapp unter dem festen Kopf. Aktiv ist der letzte
    // Bereich, dessen Anfang sie schon passiert hat.
    var linie = (kopf ? kopf.offsetHeight : 0) + 48;
    var aktiv = -1;
    ziele.forEach(function (ziel, i) {
      if (ziel && ziel.getBoundingClientRect().top <= linie) aktiv = i;
    });
    links.forEach(function (a, i) {
      if (i === aktiv) a.setAttribute('aria-current', 'location');
      else a.removeAttribute('aria-current');
    });
  }

  function anstossen() {
    if (wartet) return;
    wartet = true;
    requestAnimationFrame(aktualisieren);
  }

  addEventListener('scroll', anstossen, { passive: true });
  addEventListener('resize', anstossen);
  addEventListener('hashchange', anstossen);
  aktualisieren();
})();

/* Menü-Schublade fürs Handy.
   Der Knopf steht mit `hidden` im HTML und wird erst hier freigeschaltet –
   ohne JavaScript bleibt die Navigation als normale Leiste sichtbar.
   Eine Schublade, die über der Seite liegt, ist ein Dialog: Der Fokus
   gehört hinein und darf nicht dahinter entwischen, Esc schließt, und der
   Fokus kehrt zum Knopf zurück. Genau daran scheitern die meisten. */
(function () {
  var knopf = document.querySelector('.menue-knopf');
  var kopf = document.querySelector('.kopf');
  var lade = document.getElementById('schublade');
  var schleier = document.querySelector('.schublade__schleier');
  var zuKnopf = document.querySelector('.schublade__zu');
  if (!knopf || !kopf || !lade || !schleier || !zuKnopf) return;

  document.documentElement.classList.add('js-nav');
  knopf.hidden = false;

  function offen() { return knopf.getAttribute('aria-expanded') === 'true'; }

  // Nur was wirklich sichtbar ist, kommt in den Fokuslauf.
  function ziele() {
    return Array.prototype.filter.call(
      lade.querySelectorAll('a[href], button'),
      function (el) { return el.offsetParent !== null || el === zuKnopf; }
    );
  }

  function auf() {
    kopf.classList.add('kopf--offen');
    knopf.setAttribute('aria-expanded', 'true');
    schleier.hidden = false;
    document.body.style.overflow = 'hidden';   // Seite dahinter nicht mitscrollen
    // preventScroll: sonst scrollt der Browser das frisch fokussierte
    // Element in den Blick – und die Seite springt bei jedem Öffnen.
    zuKnopf.focus({ preventScroll: true });
  }

  function zu(fokusZurueck) {
    kopf.classList.remove('kopf--offen');
    knopf.setAttribute('aria-expanded', 'false');
    schleier.hidden = true;
    document.body.style.overflow = '';
    if (fokusZurueck) knopf.focus({ preventScroll: true });
  }

  knopf.addEventListener('click', function () { offen() ? zu(false) : auf(); });
  zuKnopf.addEventListener('click', function () { zu(true); });
  schleier.addEventListener('click', function () { zu(false); });

  // Ein Sprung im Menü schließt es, sonst verdeckt es sein eigenes Ziel.
  lade.addEventListener('click', function (e) {
    if (offen() && e.target.closest('a')) zu(false);
  });

  document.addEventListener('keydown', function (e) {
    if (!offen()) return;
    if (e.key === 'Escape') { zu(true); return; }
    if (e.key !== 'Tab') return;

    // Fokus im Dialog halten.
    var liste = ziele();
    if (!liste.length) return;
    var erstes = liste[0], letztes = liste[liste.length - 1];
    if (!lade.contains(document.activeElement)) { e.preventDefault(); erstes.focus(); return; }
    if (e.shiftKey && document.activeElement === erstes) { e.preventDefault(); letztes.focus(); }
    else if (!e.shiftKey && document.activeElement === letztes) { e.preventDefault(); erstes.focus(); }
  });
})();

/* Saubere Adressen.
   Zwei Dinge, die vorher in der Adressleiste standen und dort nicht
   hingehören:

   1. `/index.html`. Dieselbe Seite ist unter `/` und unter
      `/index.html` erreichbar. Alle Verweise zeigen inzwischen auf den
      Ordner, aber ein altes Lesezeichen oder ein getippter Pfad landet
      weiter auf der langen Form – die wird hier stillschweigend
      verkürzt. Für Suchmaschinen steht zusätzlich ein canonical im
      Kopf; das Aufräumen hier ist nur fürs Auge.

   2. `#seitenanfang`. Das Logo und „Nach oben“ springen an den Anfang.
      Die Sprungmarke steht im href, damit das ohne JavaScript
      funktioniert – geteilt wird so ein Link aber nie, also gehört er
      nicht in die Adresse.

   replaceState statt pushState: sonst wächst die Zurück-Liste bei jedem
   Klick auf „Nach oben“ um einen Eintrag, und Zurück führt nicht mehr
   dahin, wo man herkam. Die Sprungmarken der Bereiche (#leistungen und
   die anderen) bleiben bewusst stehen: Genau die machen einen Einseiter
   verlinkbar. */
(function () {
  if (!window.history || !history.replaceState) return;

  var kurz = location.pathname.replace(/index\.html$/, '');
  if (kurz !== location.pathname) {
    history.replaceState(null, '', kurz + location.search + location.hash);
  }

  document.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('a[href="#seitenanfang"]') : null;
    if (!a) return;
    e.preventDefault();
    // Fokus wandert mit, sonst tabbt man nach dem Sprung dort weiter,
    // wo man vorher war. preventScroll, damit das Setzen nicht selbst
    // schon springt – scrollen soll die Seite weich, wie im CSS gesetzt.
    var anfang = document.getElementById('seitenanfang');
    if (anfang) anfang.focus({ preventScroll: true });
    window.scrollTo({ top: 0 });
    history.replaceState(null, '', location.pathname + location.search);
  });
})();

/* Das Leistungen-Feld im Kopf.
   Im HTML steht „Leistungen“ als ganz normaler Link auf /leistungen/,
   daneben ein versteckter Pfeilknopf. Ohne dieses Skript bleibt es dabei:
   ein Link, der funktioniert, und kein Knopf, der nichts tut.

   Mit Skript werden beide zu einem einzigen Knopf verschmolzen. Ein Klick
   klappt dann das Feld auf, statt auf die Seite zu springen – auf die
   Übersicht führt der Balken „Alle Leistungen“ unten im Feld. Ein echtes
   <button> statt eines Links mit role="button": nur so stimmen
   Tastatur (Leertaste!) und Screenreader-Ausgabe von allein.

   Aufgeklappt wird per Klick. Beim Überfahren mit der Maus aufzuklappen
   sieht hübsch aus und ist für Touch und Tastatur unbrauchbar.

   Auf dem Handy ist dasselbe Feld keine schwebende Fläche, sondern eine
   eingerückte Unterliste in der Schublade. Dort darf es nicht beim ersten
   Klick daneben wieder zuklappen – deshalb fragt `schwebt()` nach, welche
   der beiden Gestalten gerade gilt, statt die Breite zu raten. */
(function () {
  var aus = document.querySelector('.nav-aus');
  var zeile = aus && aus.querySelector('.nav-aus__zeile');
  var link = zeile && zeile.querySelector('a');
  var pfeil = aus && aus.querySelector('.nav-aus__knopf');
  var feld = document.getElementById('nav-leistungen');
  if (!aus || !zeile || !link || !pfeil || !feld) return;

  var knopf = document.createElement('button');
  knopf.type = 'button';
  knopf.className = 'nav-aus__auf';
  knopf.setAttribute('aria-expanded', 'false');
  knopf.setAttribute('aria-controls', 'nav-leistungen');
  while (link.firstChild) knopf.appendChild(link.firstChild);  // Symbol und Wort
  knopf.appendChild(pfeil.querySelector('svg'));               // der Pfeil
  zeile.replaceChild(knopf, link);
  pfeil.parentNode.removeChild(pfeil);

  function offen() { return knopf.getAttribute('aria-expanded') === 'true'; }
  function schwebt() { return getComputedStyle(feld).position === 'absolute'; }

  function auf() {
    knopf.setAttribute('aria-expanded', 'true');
    feld.hidden = false;
  }

  function zu(fokusZurueck) {
    knopf.setAttribute('aria-expanded', 'false');
    feld.hidden = true;
    if (fokusZurueck) knopf.focus({ preventScroll: true });
  }

  knopf.addEventListener('click', function () { offen() ? zu(false) : auf(); });

  // Ein Sprung im Feld schließt es, sonst verdeckt es sein eigenes Ziel.
  feld.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('a')) zu(false);
  });

  // Daneben klicken schließt (WCAG 1.4.13: Eingeblendetes muss wegzubekommen
  // sein, ohne den Zeiger zu bewegen oder die Seite zu verlassen).
  document.addEventListener('click', function (e) {
    if (offen() && schwebt() && !aus.contains(e.target)) zu(false);
  });

  // Esc schließt. Im Capture-Lauf, damit die Schublade dahinter offen
  // bleibt – sonst nimmt ein einziges Esc auf dem Handy beides mit.
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape' || !offen()) return;
    e.stopPropagation();
    zu(true);
  }, true);

  // Wandert der Fokus ganz aus dem Menüpunkt heraus, ist das Feld erledigt.
  aus.addEventListener('focusout', function (e) {
    if (offen() && schwebt() && !aus.contains(e.relatedTarget)) zu(false);
  });
})();
