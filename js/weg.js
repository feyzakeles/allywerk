/* Die Prozessspur auf den Leistungsseiten: Der Abschnitt bleibt
   stehen, und die Halte kommen nacheinander, einer je Scrollstück.
   Was einmal da ist, bleibt da. Die Linie wächst mit.

   **Der Ruhezustand ist der fertige.** Im Stylesheet stehen alle Halte
   sichtbar und die Linie voll. Erst dieses Skript setzt `js-weg` auf
   <html>, und erst dann wird etwas unsichtbar. Ohne Skript, bei
   prefers-reduced-motion, unter 64 rem und bei eingeschalteter Ruhe
   steht die ganze Spur einfach da. Ein Halt, der unsichtbar
   hängenbleibt, wäre hier der schlimmste denkbare Fehler.

   **Unter 56 rem gar nicht erst.** Dort stapelt sich die Spur
   untereinander; eine klebende Sektion, die vier Bildschirme lang
   nichts tut als vier Zeilen einzublenden, ist auf dem Telefon ein
   Hindernis, kein Erzählen.

   Die Grenze lag bis zum 24.12.2026 bei 64 rem. Das schloss ein
   Browserfenster aus, das nicht über den ganzen Schirm geht – bei
   Feyza bewegte sich deshalb nichts. 56 rem ist dieselbe Grenze, ab
   der die Spur ohnehin waagerecht steht; Telefone und hochkant
   gehaltene Tablets bleiben darunter.

   Dazu eine Schranke nach der Hoehe. Sie lag bis zum 24.12.2026 bei
   40 rem, also 640 px - und damit knapp **ueber** Feyzas Fenster von
   rund 625 px. Auf ihrem Schirm lief deshalb keine einzige Buehne.

   Jetzt 38 rem, also 608 px. Auch diese Zahl ist gemessen, nicht
   geraten: Der Inhalt jeder Buehne auf jeder Seite wurde bei 608 px
   Fensterhoehe und in drei Breiten nachgerechnet (896, 1000 und
   1280 px). Alles passt; am knappsten der Bogen auf
   /barrierefreiheit/ mit 591 von 608 px bei 896 px Breite.

   Tiefer geht es nicht ohne Verlust: Bei 544 px ragt derselbe Bogen
   47 px hinaus.

   **Es zählt die Lage, nicht ein Ereignis** – dieselbe Technik wie bei
   js/buehne.js und js/auftritt.js. Ein IntersectionObserver meldet nur
   Zustandswechsel und kann bei einem Schwung am Rad einen ganzen Halt
   überspringen; hier wird bei jedem Bild nachgerechnet, wie weit die
   Bühne durchlaufen ist.

   **Kein Framer Motion, keine Bibliothek.** Diese Website hat keinen
   Bauschritt und keine einzige Abhängigkeit. `useScroll` und
   `useTransform` machen nichts, was ein Rechteck pro Bild und eine
   Division nicht auch tun. */
(function () {
  if (!window.matchMedia) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  var wurzel = document.documentElement;
  var gross = matchMedia('(min-width: 56rem) and (min-height: 38rem)');
  var buehnen = [].slice.call(document.querySelectorAll('.wegbuehne'));
  if (!buehnen.length) return;

  /* Seit dem 23.12.2026 kann eine Seite mehr als eine Buehne haben:
     /barrierefreiheit/ hat den Bogen bei der Pruefung und die Spur
     beim Prozess. Jede bekommt ihre eigene Rechnung; `js-weg` auf
     <html> setzt die erste, die anspringt, und die letzte nimmt es
     wieder weg. */
  var laufende = 0;
  buehnen.forEach(einrichten);

  function einrichten(buehne) {
  /* Der Fortschritt wird als Eigenschaft gesetzt und vererbt sich nach
     unten. Beim Bogen liest ihn der Pfad im <svg>, und das ist ein
     Geschwister der Liste - deshalb muss er auf .bogen sitzen, dem
     gemeinsamen Vorfahren, nicht auf der Liste. Bei der Gabel auf
     /webdesign/ ist es genauso.

     `.appspur` ist die Bildbuehne auf /app/ (seit 24.12.2026): links
     drei Saetze, die nacheinander kommen, rechts das Handy. Eine Linie
     hat sie nicht, --fortschritt laeuft dort also ins Leere - das
     stoert nicht und haelt diese Stelle frei von Sonderfaellen. */
  var spur = buehne.querySelector('.spurweg, .bogen, .gabel, .appspur');
  if (!spur) return;

  var halte = [].slice.call(spur.querySelectorAll('.halt'));
  var n = halte.length;
  if (n < 2) return;

  /* Normalerweise steht beim ersten Bild schon einer da: Eine Spur,
     die leer anfaengt, sieht aus, als fehle etwas. Bei der Gabel auf
     /webdesign/ ist es umgekehrt - dort sind es zwei Wege, und wenn
     einer von Anfang an steht, taucht nur der andere auf. Diese
     Buehne faengt deshalb bei null an. */
  var abNull = buehne.classList.contains('wegbuehne--ab-null');

  var wartet = false, laeuft = false, stand = -1, notbremse = null;

  // Wie weit die Buehne wandert, bis der letzte Halt steht: ihre Hoehe
  // abzueglich des Fensters, das darin stehen bleibt.
  function reise() {
    return Math.max(1, buehne.offsetHeight - window.innerHeight);
  }

  function zeigen(anzahl, teil) {
    if (anzahl !== stand) {
      for (var k = 0; k < n; k++) {
        halte[k].classList.toggle('halt--da', k < anzahl);
      }
      stand = anzahl;
    }
    spur.style.setProperty('--fortschritt', teil);
  }

  function nachsehen() {
    wartet = false;
    if (!laeuft) return;
    var oben = -buehne.getBoundingClientRect().top;
    var teil = Math.min(1, Math.max(0, oben / reise()));
    // Beim ersten Bild steht einer da, am Ende alle - und der letzte
    // kommt ein Stueck vor der Freigabe, damit die Spur nicht im
    // selben Augenblick fertig wird und weiterscrollt.
    //
    // Faengt die Buehne bei null an, wird die Strecke in n+1 Stuecke
    // geteilt: erst nichts, dann einer nach dem anderen.
    zeigen(abNull ? Math.min(n, Math.floor(teil * (n + 1)))
                  : Math.min(n, Math.floor(teil * n) + 1), teil);
  }

  function anstossen() {
    if (wartet) return;
    wartet = true;
    requestAnimationFrame(nachsehen);
  }

  function alleZeigen() {
    for (var k = 0; k < n; k++) halte[k].classList.add('halt--da');
    spur.style.setProperty('--fortschritt', 1);
    stand = n;
  }

  function an() {
    if (laeuft) return;
    laeuft = true;
    if (laufende++ === 0) wurzel.classList.add('js-weg');
    addEventListener('scroll', anstossen, { passive: true });
    addEventListener('resize', anstossen, { passive: true });
    stand = -1;
    nachsehen();
    // Notbremse. Was nach zwoelf Sekunden noch unsichtbar ist, wird es
    // sofort - gleich, wo es steht und warum es uebersehen wurde.
    if (notbremse) clearTimeout(notbremse);
    notbremse = setTimeout(function () {
      if (laeuft && stand < n) alleZeigen();
    }, 12000);
  }

  function aus() {
    if (!laeuft) return;
    laeuft = false;
    removeEventListener('scroll', anstossen);
    removeEventListener('resize', anstossen);
    if (notbremse) { clearTimeout(notbremse); notbremse = null; }
    if (--laufende === 0) wurzel.classList.remove('js-weg');
    for (var k = 0; k < n; k++) halte[k].classList.remove('halt--da');
    spur.style.removeProperty('--fortschritt');
    stand = -1;
  }

  function pruefen() {
    if (gross.matches && !wurzel.classList.contains('ruhe')) an();
    else aus();
  }

  if (gross.addEventListener) gross.addEventListener('change', pruefen);
  else if (gross.addListener) gross.addListener(pruefen);

  // Die Ruhe-Schaltung sitzt auf <html>; wer sie mitten im Besuch
  // einschaltet, soll sofort die ganze Spur bekommen.
  if (window.MutationObserver) {
    new MutationObserver(pruefen).observe(wurzel,
      { attributes: true, attributeFilter: ['class'] });
  }

  pruefen();
  }
})();
