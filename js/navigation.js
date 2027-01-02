/* Kopf und Menü.
   Vier kleine Dinge, mehr nicht: Adressen aufräumen, das Menü öffnen und
   schließen, das Thema umschalten, den Scrollstand anzeigen.

   Grundregel überall: Jedes Bedienelement steht mit `hidden` im HTML und
   wird erst hier freigeschaltet. Ohne JavaScript gibt es keinen Knopf,
   der nichts tut – und das Menü bleibt als gewöhnliche Liste stehen. */

/* --------------------------------- Alte Sprungmarken auf /webdesign/ */
/* Barrierefreiheit und Umsetzung waren vom 16. bis zum 18.12.2026
   Abschnitte von /webdesign/ und standen in dieser Form im Menü, in der
   Fußzeile und in der Leistungsliste. Seit dem 18.12. sind sie
   Abschnitte von /barrierefreiheit/.

   Eine Sprungmarke lässt sich auf GitHub Pages nicht serverseitig
   weiterleiten – der Teil hinter dem # erreicht den Server nie.
   Deshalb hier: Wer mit einer alten Adresse ankommt, wird einmal
   weitergeschickt. replace statt assign, damit der Zurück-Knopf nicht
   in einer Schleife landet. Sofort, nicht nach ein paar Sekunden:
   WCAG 2.2.1 erlaubt die Zeit 0 ausdrücklich. */
(function () {
  if (!/\/webdesign\/?$/.test(location.pathname)) return;
  var marke = location.hash.replace('#', '');
  if (marke !== 'barrierefreiheit' && marke !== 'umsetzung') return;
  // Die Pruefung ist dort der erste Abschnitt und traegt die h1 -
  // dorthin fuehrt die nackte Adresse, keine Sprungmarke noetig.
  location.replace(marke === 'umsetzung'
    ? '../barrierefreiheit/#umsetzung'
    : '../barrierefreiheit/');
})();

/* ---------------------------------------------------- Saubere Adressen */
/* Zwei Dinge, die vorher in der Adressleiste standen und dort nicht
   hingehören:

   1. `/index.html`. Dieselbe Seite ist unter `/` und unter
      `/index.html` erreichbar. Alle Verweise zeigen inzwischen auf den
      Ordner, aber ein altes Lesezeichen oder ein getippter Pfad landet
      weiter auf der langen Form – die wird hier stillschweigend
      verkürzt. Für Suchmaschinen steht zusätzlich ein canonical im
      Kopf; das Aufräumen hier ist nur fürs Auge.

   2. `#seitenanfang`. Die Marke und „Nach oben“ springen an den Anfang.
      Die Sprungmarke steht im href, damit das ohne JavaScript
      funktioniert – geteilt wird so ein Link aber nie, also gehört er
      nicht in die Adresse.

   replaceState statt pushState: sonst wächst die Zurück-Liste bei jedem
   Klick auf „Nach oben“ um einen Eintrag, und Zurück führt nicht mehr
   dahin, wo man herkam. */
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

/* ------------------------------------------------------------- Menü */
/* Die Vollbildfläche ist ein Dialog: Der Fokus gehört hinein und darf
   nicht dahinter entwischen, Esc schließt, und der Fokus kehrt zum Knopf
   zurück. Genau daran scheitern die meisten.

   role und aria-modal werden erst hier gesetzt. Stünden sie im HTML,
   läge ohne JavaScript ein Dialog auf der Seite, den niemand schließen
   kann – und der Navigationsbereich als Landmarke wäre weg. */
(function () {
  var knopf  = document.querySelector('.pille__menue');
  var kasten = document.getElementById('menue');
  var zu     = kasten && kasten.querySelector('.menue__zu');
  var kopf   = document.querySelector('.kopf');
  if (!knopf || !kasten || !zu || !kopf) return;

  document.documentElement.classList.add('js-menue');
  knopf.hidden = false;
  zu.hidden = false;
  kasten.hidden = true;
  // Ab hier erledigt `hidden` das Ausblenden. Die Notklasse aus dem
  // <head>, die die Liste bis hierher zugehalten hat, muss weg - sonst
  // bliebe das Menue auch beim Oeffnen unsichtbar.
  document.documentElement.classList.remove('js-menue-zu');
  kasten.setAttribute('role', 'dialog');
  kasten.setAttribute('aria-modal', 'true');
  kasten.setAttribute('aria-label', 'Menü');

  function offen() { return knopf.getAttribute('aria-expanded') === 'true'; }

  function auf() {
    kasten.hidden = false;
    kopf.classList.add('kopf--menue');
    knopf.setAttribute('aria-expanded', 'true');
    document.body.style.overflow = 'hidden';   // Seite dahinter nicht mitscrollen
    // preventScroll: sonst scrollt der Browser das frisch fokussierte
    // Element in den Blick – und die Seite springt bei jedem Öffnen.
    zu.focus({ preventScroll: true });
  }

  function schliessen(fokusZurueck) {
    kasten.hidden = true;
    kopf.classList.remove('kopf--menue');
    knopf.setAttribute('aria-expanded', 'false');
    document.body.style.overflow = '';
    if (fokusZurueck) knopf.focus({ preventScroll: true });
  }

  knopf.addEventListener('click', function () { offen() ? schliessen(false) : auf(); });
  zu.addEventListener('click', function () { schliessen(true); });

  // Ein Sprung im Menü schließt es, sonst verdeckt es sein eigenes Ziel.
  kasten.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('a')) schliessen(false);
  });

  document.addEventListener('keydown', function (e) {
    if (!offen()) return;
    if (e.key === 'Escape') { schliessen(true); return; }
    if (e.key !== 'Tab') return;

    // Fokus im Dialog halten.
    var liste = kasten.querySelectorAll('a[href], button');
    if (!liste.length) return;
    var erstes = liste[0], letztes = liste[liste.length - 1];
    if (!kasten.contains(document.activeElement)) { e.preventDefault(); erstes.focus(); return; }
    if (e.shiftKey && document.activeElement === erstes) { e.preventDefault(); letztes.focus(); }
    else if (!e.shiftKey && document.activeElement === letztes) { e.preventDefault(); erstes.focus(); }
  });
})();

/* ------------------------------------------- Seite, auf der man steht */
/* Dreizehn Punkte im Menü – einer davon ist der, auf dem man gerade ist.
   Der Verweis auf einen Abschnitt (webdesign/#umsetzung) zählt nicht mit,
   sonst wären auf /webdesign/ gleich drei Punkte markiert. */
(function () {
  var kasten = document.getElementById('menue');
  if (!kasten) return;
  var hier = location.pathname.replace(/index\.html$/, '');
  Array.prototype.forEach.call(kasten.querySelectorAll('.menue__nav a[href]'), function (a) {
    if (a.hash) return;
    if (a.pathname.replace(/index\.html$/, '') === hier) {
      a.setAttribute('aria-current', 'page');
    }
  });
})();

/* ------------------------------------------------------------ Thema */
/* Gespeichert wird nur eine ausdrückliche Wahl. Wer nichts anfasst,
   bekommt weiter das, was das Betriebssystem sagt – und merkt es auch,
   wenn es dort umschaltet: Dann wechselt die Beschriftung mit.
   Gesetzt wird das Thema schon im <head>, sonst blitzt beim
   Seitenwechsel kurz das falsche auf. Hier steht nur der Umschalter. */
(function () {
  var knopf    = document.querySelector('.pille__thema');
  var trenner  = document.querySelector('.pille__trenner');
  var wort     = document.getElementById('thema-wort');
  if (!knopf || !wort) return;

  // Die Tab-Reihenfolge folgt der mobilen Anordnung Thema – Logo – Menü.
  var pille = knopf.parentNode;
  var bahn = pille.parentNode;
  var platz = knopf.nextSibling;
  if (window.matchMedia) {
    var mobil = matchMedia('(max-width:42rem)');
    function anordnen() {
      var fokus = document.activeElement === knopf;
      if (mobil.matches) bahn.insertBefore(knopf, bahn.firstChild);
      else pille.insertBefore(knopf, platz);
      if (fokus) knopf.focus({preventScroll:true});
    }
    anordnen();
    if (mobil.addEventListener) mobil.addEventListener('change', anordnen);
    else mobil.addListener(anordnen);
  }

  knopf.hidden = false;
  if (trenner) trenner.hidden = false;

  var system = window.matchMedia ? matchMedia('(prefers-color-scheme: dark)') : null;

  function dunkel() {
    var gesetzt = document.documentElement.getAttribute('data-theme');
    if (gesetzt === 'dark') return true;
    if (gesetzt === 'light') return false;
    return !!(system && system.matches);
  }

  function beschriften() {
    wort.textContent = dunkel() ? 'Helles Thema einschalten' : 'Dunkles Thema einschalten';
  }

  beschriften();
  if (system && system.addEventListener) system.addEventListener('change', beschriften);

  knopf.addEventListener('click', function () {
    var neu = dunkel() ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', neu);
    try { localStorage.setItem('allywerk-thema', neu === 'dark' ? 'dunkel' : 'hell'); } catch (e) {}
    beschriften();
  });
})();

/* ------------------------------------------------------- Scrollstand */
/* Reine Anzeige, im HTML mit aria-hidden. Eine Zahl, die sich bei jeder
   Scrollbewegung ändert, wäre im Screenreader nur Lärm. */
(function () {
  var feld = document.querySelector('.pille__stand');
  if (!feld) return;
  feld.hidden = false;

  var wartet = false;

  function rechnen() {
    wartet = false;
    var d = document.documentElement;
    var weg = d.scrollHeight - window.innerHeight;
    var teil = weg > 8 ? Math.min(1, Math.max(0, window.scrollY / weg)) : 0;
    feld.textContent = Math.round(teil * 100) + ' %';
  }

  function anstossen() {
    if (wartet) return;
    wartet = true;
    requestAnimationFrame(rechnen);
  }

  addEventListener('scroll', anstossen, { passive: true });
  addEventListener('resize', anstossen);
  rechnen();
})();

/* ------------------------------------------- Balken hinter dem Kopf */
/* Auf der Startseite schwebt der Kopf durchsichtig – über der Tafel
   wie über allem danach. Umgeschaltet werden nur die Farben: Sobald man
   an der Tafel vorbei ist, steht der Kopf über hellem Inhalt, und die
   weiße Marke wäre unsichtbar. Dafür setzt dieses Stück `kopf--fest`.

   Umgeschaltet wird, kurz bevor die Tafel oben verschwindet, nicht erst
   danach – sonst steht die weiße Marke einen Augenblick auf Hell. */
(function () {
  var kopf  = document.querySelector('.kopf');
  var tafel = document.querySelector('.hero__tafel');
  var oben  = document.querySelector('.nach-oben');
  if (!kopf || !tafel) return;

  var wartet = false;

  function pruefen() {
    wartet = false;
    var unten = tafel.getBoundingClientRect().bottom;
    kopf.classList.toggle('kopf--fest', unten <= kopf.offsetHeight + 8);
    if (oben) oben.classList.toggle('nach-oben--da', unten <= 0);
  }

  function anstossen() {
    if (wartet) return;
    wartet = true;
    requestAnimationFrame(pruefen);
  }

  addEventListener('scroll', anstossen, { passive: true });
  addEventListener('resize', anstossen);
  pruefen();
})();

/* ------------------------------------ Nach oben auf den Unterseiten */
/* Dort gibt es keinen Kopfbereich, an dem sich der Knopf ausrichten
   könnte – er kommt, sobald man eine gute Fensterhöhe weit gescrollt
   hat. Der Block darüber kümmert sich um die Startseite; dieser steigt
   dann aus, damit nicht zwei Regeln denselben Knopf schalten. */
(function () {
  var oben = document.querySelector('.nach-oben');
  if (!oben || document.querySelector('.hero__tafel')) return;

  var wartet = false;

  function pruefen() {
    wartet = false;
    oben.classList.toggle('nach-oben--da', window.scrollY > window.innerHeight * 0.7);
  }

  function anstossen() {
    if (wartet) return;
    wartet = true;
    requestAnimationFrame(pruefen);
  }

  addEventListener('scroll', anstossen, { passive: true });
  addEventListener('resize', anstossen);
  pruefen();
})();
