/* Kurzcheck auf allywerk.de/check

   Die Seite liegt bei GitHub Pages und kann selbst nichts abrufen – fremde
   Seiten zu laden verbietet CORS. Das übernimmt ein Cloudflare Worker, der
   nur prüft und nichts speichert. Seine Adresse steht unten.

   Solange DIENST leer ist, sagt das Formular ehrlich, dass der Dienst noch
   nicht verbunden ist, statt stumm zu scheitern. */
(function () {
  var DIENST = 'https://kurzcheck.shrill-wind-658d.workers.dev/';

  var form = document.getElementById('pruefform');
  if (!form) return;
  var feld = document.getElementById('adresse');
  var los = document.getElementById('losknopf');
  var stand = document.getElementById('pruefstand');
  var ergebnis = document.getElementById('ergebnis');
  var weiter = document.getElementById('weiter');
  var ampel = document.getElementById('ampel');
  var adresseAus = document.getElementById('ergebnis-adresse');
  var pdfknopf = document.getElementById('pdfknopf');
  var letztes = null;

  var WORTE = { gruen: 'In Ordnung', gelb: 'Könnte besser sein', rot: 'Hier ist etwas zu tun' };
  var ZEICHEN = { gruen: '✓', gelb: '!', rot: '✗' };

  /* Die acht Kernpunkte in drei Gruppen. Die Kennungen kommen aus dem
     Worker; was er spaeter dazulegt und hier noch nicht steht, landet
     unter "Weiteres" statt unter den Tisch zu fallen. */
  var GRUPPEN = [
    { name: 'Barrierefreiheit', ids: ['lang', 'alt', 'ueberschriften', 'labels'] },
    { name: 'Auffindbarkeit',   ids: ['titel', 'beschreibung'] },
    { name: 'Pflichtangaben',   ids: ['recht', 'https'] }
  ];
  /* Gelb zaehlt halb. Das steht so auch unter der Auswertung - eine
     Zahl, deren Rechenweg man nicht nachlesen kann, ist geraten. */
  var GEWICHT = { gruen: 1, gelb: 0.5, rot: 0 };
  var DRANG = { rot: 'Dringend', gelb: 'Lohnt sich' };
  var UMFANG = 2 * Math.PI * 52;      // Ring in der Vorlage: r = 52

  function ziffer(n) {
    return (Math.round(n * 10) / 10).toString().replace('.', ',');
  }

  function melde(text, art) {
    stand.textContent = text;
    stand.className = 'pruefstand' + (art ? ' pruefstand--' + art : '');
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var wert = feld.value.trim();
    if (!wert) { melde('Bitte tragen Sie die Adresse Ihrer Website ein.', 'fehler'); feld.focus(); return; }
    if (!DIENST) {
      melde('Der Prüfdienst ist noch nicht verbunden. Schreiben Sie mir an info@allywerk.de, ich prüfe Ihre Seite von Hand.', 'fehler');
      return;
    }
    ergebnis.hidden = true; weiter.hidden = true;
    los.disabled = true;
    melde('Ihre Seite wird geladen und geprüft – einen Moment.');

    fetch(DIENST, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ url: wert }),
    })
      .then(function (r) { return r.json().then(function (d) { return { ok: r.ok, d: d }; }); })
      .then(function (a) {
        los.disabled = false;
        if (!a.ok || a.d.fehler) { melde(a.d.fehler || 'Das hat nicht geklappt. Bitte später noch einmal.', 'fehler'); return; }
        zeige(a.d);
      })
      .catch(function () {
        los.disabled = false;
        melde('Der Prüfdienst war nicht erreichbar. Bitte später noch einmal.', 'fehler');
      });
  });

  function zeige(d) {
    letztes = d;
    melde('');
    ampel.className = 'ampel ampel--' + d.note;
    adresseAus.textContent = d.geprueft;
    document.getElementById('ergebnis-titel').textContent =
      WORTE[d.note] + ' – ' + d.rote + ' rot, ' + d.gelbe + ' gelb, ' + (d.punkte.length - d.rote - d.gelbe) + ' grün';

    bilanz(d);
    dringendste(d);

    /* Die acht Befunde stehen seit dem 23.12.2026 nur noch im PDF.
       Auf der Seite bleiben die Zahlen und die dringendsten Punkte -
       alles Weitere nimmt man mit, statt es zu scrollen. */

    /* Der Weg nach vorn steht immer da, auch wenn alles gruen ist -
       dann erst recht, denn dann hat ein Werkzeug acht Punkte geprueft
       und alles andere nicht gesehen. Nur die Ueberschrift passt sich an. */
    var sauber = !d.rote && !d.gelbe;
    document.getElementById('weiter-titel').textContent =
      sauber ? 'Sieht sauber aus. Ein Werkzeug sieht aber nur die Hälfte.'
             : 'Und wie wird das behoben?';
    ergebnis.hidden = false;
    weiter.hidden = false;

    /* Der Fokus geht auf die Ueberschrift des Ergebnisses - ein
       Screenreader liest damit vor, was herausgekommen ist. Gescrollt
       wird aber zum Pfeil darunter: Er zeigt weiter, und weil die acht
       Befunde nur noch im PDF stehen, steht das ganze Ergebnis darueber
       mit im Bild. preventScroll, damit das Scrollen des Fokus dem
       Sprung nicht zuvorkommt.

       Erst im zweiten Bild messen: Vorher ist der Block gerade erst
       sichtbar geworden und seine Hoehe steht noch nicht fest. */
    var kopf = document.getElementById('ergebnis-titel');
    try { kopf.focus({ preventScroll: true }); } catch (e) { kopf.focus(); }
    requestAnimationFrame(function () {
      requestAnimationFrame(function () {
        var pfeil = document.querySelector('.hinunter');
        var zahl = document.querySelector('.bilanz');
        if (!pfeil) return;
        var y = window.pageYOffset;
        // So weit, dass der Pfeil unten im Bild steht - plus etwas Luft.
        var zumPfeil = y + pfeil.getBoundingClientRect().bottom - window.innerHeight + 16;
        /* Aber nie weiter, als dass die Auswertung oben anstoesst. Auf
           dem Telefon ist der Block hoeher als das Fenster; ohne diese
           Grenze landete man beim Pfeil, und die Zahl, nach der man
           gefragt hat, stuende ausserhalb. Dann steht eben der Pfeil
           knapp unter dem Rand - eine Fingerbewegung entfernt.
           88px ist, was scroll-padding-top fuer die klebende Kopfzeile
           freihaelt. */
        var grenze = zahl ? y + zahl.getBoundingClientRect().top - 88 : zumPfeil;
        window.scrollTo({ top: Math.max(0, Math.min(zumPfeil, grenze)) });
      });
    });
  }

  /* Das Ergebnis in Zahlen: ein Anteil im Ring, je Gruppe ein Balken.
     Jeder Wert steht als Text daneben; der Ring und die Balken zeigen
     nur noch einmal, was die Ziffern sagen. */
  function bilanz(d) {
    var bogen = document.getElementById('bilanz-bogen');
    var zahl = document.getElementById('bilanz-zahl');
    var bezug = document.getElementById('bilanz-bezug');
    var wand = document.getElementById('bilanz-gruppen');
    if (!bogen || !wand) return;

    var offen = d.punkte.slice();
    var zeilen = [];
    GRUPPEN.forEach(function (g) {
      var meine = offen.filter(function (p) { return g.ids.indexOf(p.id) >= 0; });
      offen = offen.filter(function (p) { return g.ids.indexOf(p.id) < 0; });
      if (meine.length) zeilen.push({ name: g.name, punkte: meine });
    });
    if (offen.length) zeilen.push({ name: 'Weiteres', punkte: offen });

    var gesamt = 0;
    d.punkte.forEach(function (p) { gesamt += GEWICHT[p.ampel] || 0; });
    var anteil = d.punkte.length ? gesamt / d.punkte.length : 0;
    zahl.textContent = Math.round(anteil * 100) + '\u202F%';
    bezug.textContent = 'von ' + d.punkte.length + ' Kernpunkten';
    bogen.style.strokeDashoffset = String(UMFANG * (1 - anteil));

    wand.textContent = '';
    zeilen.forEach(function (z) {
      var wert = 0, ton = 'gruen';
      z.punkte.forEach(function (p) {
        wert += GEWICHT[p.ampel] || 0;
        if (p.ampel === 'rot') ton = 'rot';
        else if (p.ampel === 'gelb' && ton !== 'rot') ton = 'gelb';
      });
      var li = document.createElement('li');
      li.className = 'bilanz__gruppe bilanz__gruppe--' + ton;
      var n = document.createElement('span');
      n.className = 'bilanz__name'; n.textContent = z.name;
      var w = document.createElement('span');
      w.className = 'bilanz__wert';
      w.textContent = ziffer(wert) + ' von ' + z.punkte.length;
      var bal = document.createElement('span');
      bal.className = 'bilanz__balken';
      var f = document.createElement('span');
      f.className = 'bilanz__fuell';
      // Erst im naechsten Bild setzen, sonst springt der Balken ohne Weg.
      requestAnimationFrame(function () {
        f.style.width = Math.round(wert / z.punkte.length * 100) + '%';
      });
      bal.appendChild(f);
      li.appendChild(n); li.appendChild(w); li.appendChild(bal);
      wand.appendChild(li);
    });
  }

  /* Hoechstens drei Punkte, rot vor gelb. Ist alles gruen, bleibt der
     Block weg - eine Liste mit der Ueberschrift "dringend" und nichts
     darin waere nur Laerm. */
  function dringendste(d) {
    var kasten = document.getElementById('dringend');
    var liste2 = document.getElementById('dringend-liste');
    if (!kasten || !liste2) return;

    var reihe = d.punkte.filter(function (p) { return p.ampel === 'rot'; })
      .concat(d.punkte.filter(function (p) { return p.ampel === 'gelb'; }))
      .slice(0, 3);

    liste2.textContent = '';
    if (!reihe.length) { kasten.hidden = true; return; }
    document.getElementById('dringend-titel').textContent =
      d.rote ? (reihe.length === 1 ? 'Der dringendste Punkt' : 'Die ' +
                (reihe.length === 2 ? 'zwei' : 'drei') + ' dringendsten Punkte')
             : 'Was sich noch lohnt';

    reihe.forEach(function (p, i) {
      var li = document.createElement('li');
      li.className = 'dringend__punkt dringend__punkt--' + p.ampel;
      var nr = document.createElement('span');
      nr.className = 'dringend__nr'; nr.setAttribute('aria-hidden', 'true');
      nr.textContent = String(i + 1);
      var kopf = document.createElement('div');
      kopf.className = 'dringend__kopf';
      var t = document.createElement('p');
      t.className = 'dringend__wort'; t.textContent = p.titel;
      var m = document.createElement('span');
      m.className = 'dringend__marke'; m.textContent = DRANG[p.ampel];
      kopf.appendChild(t); kopf.appendChild(m);
      var i2 = document.createElement('p');
      i2.className = 'dringend__info'; i2.textContent = p.info;
      li.appendChild(nr); li.appendChild(kopf); li.appendChild(i2);
      liste2.appendChild(li);
    });
    kasten.hidden = false;
  }

  /* jsPDF wird erst beim Klick geladen – 420 KB will niemand umsonst holen. */
  pdfknopf.addEventListener('click', function () {
    if (!letztes) return;
    pdfknopf.disabled = true;
    ladeJsPdf().then(function () { bauePdf(letztes); pdfknopf.disabled = false; })
      .catch(function () { melde('Das PDF ließ sich nicht erzeugen.', 'fehler'); pdfknopf.disabled = false; });
  });

  function ladeJsPdf() {
    if (window.jspdf) return Promise.resolve();
    return new Promise(function (fertig, schief) {
      var s = document.createElement('script');
      s.src = '../js/fremd/jspdf.umd.min.js';
      s.onload = fertig; s.onerror = schief;
      document.head.appendChild(s);
    });
  }

  function bauePdf(d) {
    var doc = new window.jspdf.jsPDF({ unit: 'mm', format: 'a4' });
    var R = 18, B = 210 - 2 * R, y = R;
    var datum = new Date().toLocaleDateString('de-DE', { day: '2-digit', month: 'long', year: 'numeric' });

    doc.setFont('helvetica', 'bold'); doc.setFontSize(9); doc.setTextColor(90, 80, 110);
    doc.text('ALLYWERK', R, y); y += 5;
    doc.setFont('helvetica', 'normal'); doc.setFontSize(8);
    doc.text('Feyza Keles · Köln · Digitale Barrierefreiheit', R, y); y += 12;

    doc.setFont('helvetica', 'bold'); doc.setFontSize(20); doc.setTextColor(46, 36, 64);
    doc.text('Kurzcheck', R, y); y += 8;
    doc.setFont('helvetica', 'normal'); doc.setFontSize(10); doc.setTextColor(99, 88, 121);
    doc.text(abspecken(d.geprueft), R, y); y += 5;
    doc.text(datum, R, y); y += 10;

    var farbe = d.note === 'gruen' ? [14, 124, 102] : d.note === 'gelb' ? [138, 75, 0] : [176, 42, 42];
    doc.setFillColor(farbe[0], farbe[1], farbe[2]);
    doc.roundedRect(R, y - 5, B, 12, 2, 2, 'F');
    doc.setTextColor(255, 255, 255); doc.setFont('helvetica', 'bold'); doc.setFontSize(11);
    var gesamt = 0;
    d.punkte.forEach(function (p) { gesamt += GEWICHT[p.ampel] || 0; });
    var prozent = d.punkte.length ? Math.round(gesamt / d.punkte.length * 100) : 0;
    doc.text(prozent + ' % erfüllt:  ' + d.rote + ' rot, ' + d.gelbe + ' gelb, ' +
             (d.punkte.length - d.rote - d.gelbe) + ' grün', R + 4, y + 2.5);
    y += 16;

    d.punkte.forEach(function (p) {
      if (y > 250) { doc.addPage(); y = R; }
      var f = p.ampel === 'gruen' ? [14, 124, 102] : p.ampel === 'gelb' ? [138, 75, 0] : [176, 42, 42];
      doc.setTextColor(f[0], f[1], f[2]); doc.setFont('helvetica', 'bold'); doc.setFontSize(10);
      doc.text(ZEICHEN[p.ampel] === '✓' ? 'OK' : ZEICHEN[p.ampel] === '!' ? '!' : 'X', R, y);
      doc.setTextColor(46, 36, 64);
      doc.text(abspecken(p.titel), R + 8, y);
      y += 5;
      doc.setFont('helvetica', 'normal'); doc.setFontSize(9); doc.setTextColor(99, 88, 121);
      var zeilen = doc.splitTextToSize(abspecken((p.wcag ? 'WCAG ' + p.wcag + ' - ' : '') + p.info), B - 8);
      doc.text(zeilen, R + 8, y);
      y += zeilen.length * 4.4 + 5;
    });

    /* Hat jemand die drei BFSG-Fragen beantwortet, kommt das Ergebnis
       mit ins PDF. window.allywerkBfsg setzt js/bfsg.js; ist dort
       nichts beantwortet, steht null drin und der Abschnitt entfaellt,
       statt eine leere Ueberschrift zu drucken. */
    var bf = window.allywerkBfsg;
    if (bf) {
      if (y > 230) { doc.addPage(); y = R; }
      y += 4;
      doc.setDrawColor(228, 223, 237); doc.line(R, y, R + B, y); y += 9;
      doc.setFont('helvetica', 'bold'); doc.setFontSize(12); doc.setTextColor(46, 36, 64);
      doc.text('Betrifft das Gesetz Ihre Seite?', R, y); y += 7;
      var bfarbe = bf.note === 'gruen' ? [14, 124, 102]
                 : bf.note === 'gelb' ? [138, 75, 0] : [176, 42, 42];
      doc.setFontSize(10); doc.setTextColor(bfarbe[0], bfarbe[1], bfarbe[2]);
      doc.text(abspecken(bf.titel), R, y); y += 6;
      doc.setFont('helvetica', 'normal'); doc.setFontSize(9); doc.setTextColor(99, 88, 121);
      var bz = doc.splitTextToSize(abspecken(bf.text), B);
      doc.text(bz, R, y); y += bz.length * 4.4 + 4;
      bf.antworten.forEach(function (q) {
        doc.text(abspecken('- ' + q.frage + '  ' + (q.antwort === 'ja' ? 'Ja' : 'Nein')), R, y);
        y += 4.4;
      });
      y += 2;
      doc.setFontSize(8.5);
      doc.text(doc.splitTextToSize(abspecken(
        'Orientierung auf Grundlage Ihrer eigenen Angaben, keine Rechtsberatung.'), B), R, y);
      y += 6;
    }

    // Nur neutrale Platzhalter rastern. Kein Lösungsinhalt in der PDF-Textebene.
    var offen = d.punkte.some(function (p) {
      return p.ampel === 'rot' || p.ampel === 'gelb';
    });
    if (y + (offen ? 73 : 40) > 278) { doc.addPage(); y = R; }
    y += 6;
    doc.setFont('helvetica', 'bold'); doc.setFontSize(13); doc.setTextColor(46, 36, 64);
    doc.text(offen ? 'Lösungsvorschläge' : 'Was der Kurzcheck offenlässt', R, y);
    y += 5;
    if (offen) {
      doc.setFillColor(245, 242, 251);
      doc.roundedRect(R, y, B, 32, 3, 3, 'F');
      var bild = document.createElement('canvas');
      bild.width = 1328; bild.height = 224;
      var ctx = bild.getContext('2d');
      if (ctx) {
        ctx.fillStyle = '#f5f2fb';
        ctx.fillRect(0, 0, bild.width, bild.height);
        ctx.font = '28px Helvetica, Arial, sans-serif';
        // Der Text liegt außerhalb des Bildes. Nur sein weicher Schatten ist sichtbar.
        ctx.shadowOffsetX = 1800;
        ctx.shadowBlur = 12;
        ctx.shadowColor = 'rgba(57,42,86,.75)';
        [
          'Im Detail-Check erfahren Sie, welche Stellen auf Ihrer Website betroffen sind.',
          'Zu jedem Befund erhalten Sie eine Erklärung und einen konkreten Lösungsvorschlag.',
          'Die einzelnen Schritte beziehen sich auf die Inhalte und Funktionen Ihrer Website.',
          'Der Maßnahmenplan zeigt, welche Änderungen zuerst sinnvoll sind.',
          'Nach der Umsetzung prüfen wir die betroffenen Stellen erneut.'
        ].forEach(function (zeile, i) { ctx.fillText(zeile, -1780, 34 + i * 41); });
        var vorschau = bild.toDataURL('image/jpeg', 0.88);
        if (vorschau.indexOf('data:image/jpeg') === 0) {
          doc.addImage(vorschau, 'JPEG', R + 4, y + 2, B - 8, 28);
        }
      }
      doc.setFillColor(255, 255, 255);
      doc.roundedRect(R + B / 2 - 35, y + 10, 70, 12, 6, 6, 'F');
      doc.setTextColor(12, 103, 85); doc.setFontSize(10);
      doc.text('Lösungen im Detail-Check', R + B / 2, y + 17.3, { align: 'center' });
      doc.link(R + B / 2 - 35, y + 10, 70, 12, { url: 'https://allywerk.de/kontakt/' });
      y += 38;
    } else { y += 2; }
    doc.setFont('helvetica', 'normal'); doc.setFontSize(9.5); doc.setTextColor(82, 71, 103);
    var t = 'Der Kurzcheck erfasst nur den Quelltext Ihrer Startseite. Im Detail-Check prüfe ich bis zu sechs Seiten auch von Hand, etwa mit Tastatur und Screenreader. Sie erhalten konkrete Lösungsvorschläge, einen Maßnahmenplan, ein 30-minütiges Gespräch und eine Nachkontrolle nach vier Wochen.';
    var beschreibung = doc.splitTextToSize(t, B);
    doc.text(beschreibung, R, y);
    y += beschreibung.length * 4.4 + 4;
    doc.setFont('helvetica', 'bold'); doc.setTextColor(12, 103, 85);
    doc.text('Detail-Check anfragen  ·  149 € netto  ·  info@allywerk.de', R, y);
    doc.link(R, y - 4, doc.getTextWidth('Detail-Check anfragen  ·  149 € netto  ·  info@allywerk.de'), 6,
             { url: 'https://allywerk.de/kontakt/' });

    doc.setFontSize(7.5); doc.setFont('helvetica', 'normal'); doc.setTextColor(140, 132, 158);
    doc.text('Kurzcheck von Allywerk. Ersetzt keine vollständige Prüfung nach BFSG und ist keine Rechtsberatung.',
             R, 287);

    var name = 'Kurzcheck-' + d.geprueft.replace(/^https?:\/\//, '').replace(/[^a-z0-9.-]/gi, '-').replace(/-+$/, '');
    doc.save(name + '.pdf');
  }

  /* jsPDFs Standardschriften rechnen nach WinAnsi um – Umlaute, ß, §, €,
     Gedankenstrich und deutsche Anführungszeichen kommen alle sauber an
     (an jsPDF 4.2.1 nachgemessen). Nur was dort nicht vorkommt, muss weg,
     sonst steht im PDF ein Kästchen. */
  var WINANSI_EXTRA = '\u20AC\u201A\u0192\u201E\u2026\u2020\u2021\u02C6\u2030\u0160\u2039\u0152\u017D' +
                      '\u2018\u2019\u201C\u201D\u2022\u2013\u2014\u02DC\u2122\u0161\u203A\u0153\u017E\u0178';
  function abspecken(s) {
    var aus = '';
    String(s).split('').forEach(function (z) {
      var c = z.charCodeAt(0);
      if ((c >= 0x20 && c <= 0xFF) || WINANSI_EXTRA.indexOf(z) >= 0) aus += z;
      else if (c === 0x00B7 || c === 0x2027) aus += '\u00B7';
      else aus += '';
    });
    return aus;
  }
})();
