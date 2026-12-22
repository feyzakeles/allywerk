/* Der Fortschrittsbalken unter der Leistungsspur.

   Die Spur scrollt waagerecht; der Balken zeigt, wie weit man ist. Eine
   reine Anzeige – der Balken selbst trägt `aria-hidden`, weil er nichts
   sagt, was die Spur nicht schon sagt.

   Ohne dieses Skript bleibt er auf voller Breite stehen. Das ist der
   richtige Ruhezustand: ein Strich, keine Behauptung. Ein Balken, der
   ohne Skript bei 35 % stünde, würde etwas Falsches zeigen.

   Passt alles ins Bild (breiter Schirm, oder eine Spalte auf dem
   Telefon), nimmt er wieder die volle Breite ein – dann gibt es nichts
   zu blättern.

   Gerechnet wird nur bei `scroll` und `resize`, beides passiv. Die
   Werte kommen aus scrollWidth und clientWidth der Spur selbst; es
   werden keine Maße einzelner Kacheln gelesen. */
(function () {
  var spur = document.querySelector('.kachelwand');
  var balken = document.getElementById('kachelbalken');
  if (!spur || !balken) return;

  function rechnen() {
    var weg = spur.scrollWidth - spur.clientWidth;
    if (weg <= 1) {
      balken.style.width = '100%';
      balken.style.transform = 'translateX(0)';
      return;
    }
    // Die Breite des Balkens entspricht dem sichtbaren Anteil, mindestens
    // aber einem Fünftel - ein Strich von drei Pixeln Länge wäre keiner.
    var anteil = Math.max(20, Math.min(100, spur.clientWidth / spur.scrollWidth * 100));
    var stand = spur.scrollLeft / weg;
    balken.style.width = anteil.toFixed(2) + '%';
    balken.style.transform = 'translateX(' + (stand * (100 / anteil - 1) * 100).toFixed(2) + '%)';
  }

  spur.addEventListener('scroll', rechnen, { passive: true });
  addEventListener('resize', rechnen, { passive: true });
  rechnen();
})();
