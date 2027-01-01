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
    zuruecksetzen(); letzterBericht = null; letztes = null;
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
  var teilen = document.getElementById('pdf-teilen');
  var anhang = null;
  function zuruecksetzen() {
    anhang = null;
    if (teilen) {
      teilen.hidden = true;
      document.getElementById('pdf-meldung').textContent = '';
    }
  }
  var letzterBericht = null;
  document.querySelectorAll('.weiter__aktionen a[data-paket]').forEach(function (link) {
    link.addEventListener('click', async function (event) {
      if (!letztes || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      var daten = letztes;
      var ziel = new URL(link.href);
      try {
        if (!letzterBericht) await ladeJsPdf();
        if (daten !== letztes) return;
        var datei = letzterBericht || bauePdf(daten, false);
        var pdf = await new Promise(function (resolve, reject) {
          var reader = new FileReader();
          reader.onerror = reject;
          reader.onload = function () { resolve(reader.result.split(',')[1]); };
          reader.readAsDataURL(datei.blob);
        });
        if (daten !== letztes) return;
        var id = crypto.randomUUID();
        sessionStorage.setItem('allywerk-bericht', JSON.stringify({
          id: id, name: datei.name, pdf: pdf, zeit: Date.now()
        }));
        ziel.searchParams.set('bericht', id);
      } catch (e) { /* Ohne Browserspeicher bleibt der manuelle Upload. */ }
      if (daten === letztes) location.assign(ziel.href);
    });
  });
  function zeigeVersand(datei) {
    zuruecksetzen();
    try {
      if (navigator.share && navigator.canShare && window.File) {
        var pdf = new File([datei.blob], datei.name, {type:'application/pdf'});
        if (navigator.canShare({files:[pdf]})) anhang = pdf;
      }
    } catch (e) { anhang = null; }
    teilen.hidden = !anhang;
  }
  if (teilen) {
    teilen.addEventListener('click', async function () {
      if (!anhang) return;
      var meldung = document.getElementById('pdf-meldung');
      meldung.textContent = '';
      try {
        await navigator.share({files:[anhang],title:'Kurzcheck',text:'Kurzcheck für Allywerk – info@allywerk.de'});
      } catch (e) {
        if (e.name !== 'AbortError') meldung.textContent = 'Bitte hängen Sie die gespeicherte PDF selbst an die E-Mail an.';
      }
    });
  }

  pdfknopf.addEventListener('click', function () {
    if (!letztes) return;
    var daten = letztes;
    pdfknopf.disabled = true;
    ladeJsPdf().then(function () {
      if (daten !== letztes) return;
      var datei = letzterBericht = bauePdf(daten);
      if (teilen) zeigeVersand(datei);
    }).catch(function () {
      melde('Das PDF ließ sich nicht erzeugen. Bitte versuchen Sie es erneut.', 'fehler');
    }).finally(function () { pdfknopf.disabled = false; });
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

  function bauePdf(d, herunterladen) {
    var doc = new window.jspdf.jsPDF({ unit: 'pt', format: 'a4' });
    var ink = '#241934', green = '#0e705b', muted = '#463957';
    var url = 'https://allywerk.de/kontakt/?thema=detail-check#anfrage';
    var host = String(d.geprueft).replace(/^https?:\/\//i, '').split(/[/?#]/)[0];
    var datum = new Date().toLocaleDateString('de-DE', { day: 'numeric', month: 'long', year: 'numeric' });
    var y = 0;
    function write(str, x, top, size, bold, color, right) {
      doc.setFont('helvetica', bold ? 'bold' : 'normal');
      doc.setFontSize(size); doc.setTextColor(color || ink);
      doc.text(abspecken(str), x, top, { align: right ? 'right' : 'left' });
    }
    function wrap(str, size, width, bold) {
      doc.setFont('helvetica', bold ? 'bold' : 'normal'); doc.setFontSize(size);
      return doc.splitTextToSize(abspecken(str), width);
    }
    function header(first) {
      write('Allywerk', 40, 57, 21, true);
      write('KURZCHECK   /   STARTSEITE', 555, 56, 10, true, green, true);
      y = 94;
      if (first) {
        var size = 36;
        while (size > 16 && wrap(host, size, 515, true).length > 1) size -= 2;
        y = 86 + size;
        wrap(host, size, 515, true).forEach(function (l) {
          write(l, 40, y, size, true); y += size + 3;
        });
        y -= size - 22;
        write('Geprüfte Startseite   /   ' + datum, 40, y, 11, false, muted);
        y += 25;
      }
    }
    function space(h) {
      if (y + h > 773) { doc.addPage(); header(false); }
    }
    function paragraph(str, size) {
      wrap(str, size, 515).forEach(function (line) {
        space(2); write(line, 40, y, size, false, muted); y += 13;
      });
    }
    var order = { rot: 0, gelb: 1, gruen: 2 };
    var labels = ['Fehler', 'Prüfen', 'Unauffällig'];
    var points = d.punkte.slice().sort(function (a,b) { return order[a.ampel] - order[b.ampel]; });
    function count(key) { return points.filter(function (p) { return p.ampel === key; }).length; }
    var red = count('rot'), yellow = count('gelb');
    header(true);
    doc.setFillColor('#f2eef9'); doc.roundedRect(40, y, 515, 85, 12, 12, 'F');
    write(count('gruen') + ' von ' + points.length + ' Bereichen unauffällig', 56, y + 36, 20, true, green);
    write(red + (red === 1 ? ' Bereich' : ' Bereiche') + ' mit Fehlern   /   ' +
          yellow + (yellow === 1 ? ' Bereich' : ' Bereiche') + ' mit offenen Fragen', 56, y + 63, 11);
    y += 112;
    points.forEach(function (p) {
      var index = order[p.ampel];
      var titles = wrap(p.titel, 13, 397, true);
      var lines = wrap((p.wcag ? 'WCAG ' + p.wcag + ' - ' : '') + p.info, 10, 515);
      space(17 * titles.length + 13 * lines.length);
      write(labels[index] || 'Prüfen', 453, y, 11, true, index === 2 ? green : '#953f22');
      titles.forEach(function (l) { space(17); write(l, 40, y, 13, true); y += 17; });
      lines.forEach(function (l) { space(13); write(l, 40, y, 10, false, muted); y += 13; });
      y += 13;
    });
    var bf = window.allywerkBfsg;
    if (red || yellow) {
      space(bf ? 156 : 126);
      doc.setFillColor('#f6f3fb'); doc.roundedRect(40, y, 515, 82, 10, 10, 'F');
      // Unscharfe typografische Platzhalter ohne eingebettete Lösungstexte.
      var w = 500, h = 74, pixels = new Uint8ClampedArray(w * h * 4);
      var mask = new Float32Array(w * h);
      var seed = 19;
      function random() { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }
      [455, 474, 467].forEach(function (end, row) {
        var x = 9;
        while (x < end) {
          var letters = 2 + Math.floor(random() * 11);
          while (letters-- && x < end) {
            var top = 14 + row * 20 - Math.floor(random() * 3);
            var width = 2 + Math.floor(random() * 4);
            for (var i = 0; i < width; i++) {
              for (var j = top; j < 20 + row * 20; j++) mask[j*w+x+i] = random();
            }
            x += width + 1;
          }
          x += 4;
        }
      });
      // Separabler Weichzeichner mit zwei Durchläufen je Richtung.
      [1, w, 1, w].forEach(function (step) {
        var out = new Float32Array(mask.length);
        for (var k = 2*step; k < mask.length-2*step; k++) {
          out[k] = (mask[k-2*step]+mask[k-step]+mask[k]+mask[k+step]+mask[k+2*step])/5;
        }
        mask = out;
      });
      mask.forEach(function (a, i) {
        pixels[4*i] = 246-155*a; pixels[4*i+1] = 243-162*a;
        pixels[4*i+2] = 251-135*a; pixels[4*i+3] = 255;
      });
      doc.addImage({ data: pixels, width: w, height: h }, 'RGBA', 47.5, y+4, w, h);
      doc.setFillColor('#ffffff'); doc.roundedRect(204, y+26, 187, 30, 15, 15, 'F');
      write('Lösung im Detail-Check', 228, y+45, 12, true, green);
      doc.link(204, y+26, 187, 30, { url: url });
      y += 102;
    }
    space(bf ? 45 : 30);
    write('BFSG-Selbsteinschätzung', 40, y, 14, true); y += 18;
    if (bf) {
      paragraph(bf.titel, 11); paragraph(bf.text, 10);
      bf.antworten.forEach(function (q) {
        paragraph(q.frage + '  ' + (q.antwort === 'ja' ? 'Ja' : 'Nein'), 10);
      });
      paragraph('Erste Orientierung anhand Ihrer Angaben, keine Rechtsberatung.', 10);
    } else {
      paragraph('Keine Antworten angegeben. Eine rechtliche Einordnung bleibt offen.', 11);
    }
    y += 5;
    paragraph('Der Kurzcheck belegt keine WCAG-Konformität. Die Bedienbarkeit bleibt offen.', 10);
    var pages = doc.getNumberOfPages();
    for (var page = 1; page <= pages; page++) {
      doc.setPage(page);
      if (page === pages) {
        write('Detail-Check oder Umsetzung? Senden Sie diese PDF als Anhang an info@allywerk.de.', 40, 787, 11, true, green);
        doc.link(40, 774, 450, 18, {url:'mailto:info@allywerk.de'});
      } else {
        write('Detail-Check   /   149 € netto für bis zu 6 Seiten   /   allywerk.de/kontakt/', 40, 787, 11, true, green);
        doc.link(40, 774, 410, 18, { url: url });
      }
      write('Allywerk    /    Feyza Keles    /    Köln', 40, 812, 11, true, green);
      write('info@allywerk.de', 345, 812, 11, true, green);
      doc.link(345, 800, 105, 16, {url:'mailto:info@allywerk.de'});
      if (pages > 1) write(page + ' / ' + pages, 555, 812, 10, false, muted, true);
    }
    var name = 'Kurzcheck-' + d.geprueft.replace(/^https?:\/\//, '').replace(/[^a-z0-9.-]/gi, '-').replace(/-+$/, '');
    var datei = {name:name + '.pdf', blob:doc.output('blob')};
    if (herunterladen === false) return datei;
    var link = document.createElement('a');
    var lokal = URL.createObjectURL(datei.blob);
    link.href = lokal;
    link.download = datei.name;
    document.body.appendChild(link);
    link.click();
    link.remove();
    window.setTimeout(function () { URL.revokeObjectURL(lokal); }, 60000);
    return datei;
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

/* Beispiel mit fiktiven Daten, unabhängig vom Prüfdienst. */
(function () {
  var demo = document.querySelector('#hoerprobe .aw-formdemo');
  if (!demo) return;
  var weiter = document.getElementById('aw-weiter');
  var lesen = document.getElementById('aw-lesen');
  var mail = document.getElementById('aw-mail');
  var status = document.getElementById('aw-tonstatus');
  var meldungen = ['aw-ungenau','aw-konkret','aw-erledigt'].map(function (id) {
    return document.getElementById(id);
  });
  var aktionen = ['Verbesserten Hinweis zeigen', 'Fehlendes @ einsetzen', 'Beispiel wiederholen'];
  var stimme = window.speechSynthesis;
  var aktiv = null, schritt = 0;
  function ende() {
    aktiv = null;
    lesen.textContent = 'Hinweis anhören';
  }
  function stop() {
    if (!aktiv) return;
    ende();
    stimme.cancel();
  }
  function zeige(n) {
    stop();
    schritt = n;
    demo.dataset.schritt = String(n);
    meldungen.forEach(function (el, i) { el.hidden = i !== n; });
    mail.textContent = 'alex';
    if (n === 2) {
      var zeichen = document.createElement('mark');
      zeichen.textContent = '@';
      mail.appendChild(zeichen);
    }
    mail.appendChild(document.createTextNode('beispiel.de'));
    weiter.textContent = aktionen[n];
  }
  weiter.addEventListener('click', function () { zeige((schritt + 1) % 3); });
  zeige(0);
  weiter.hidden = false;
  if (!stimme || !window.SpeechSynthesisUtterance) return;
  var info = 'Die Hörprobe nutzt die Sprachausgabe Ihres Browsers.';
  status.textContent = info;
  lesen.hidden = false;
  lesen.addEventListener('click', function () {
    if (aktiv) { stop(); return; }
    var text = meldungen[schritt].querySelector('p').textContent;
    var ansage = new window.SpeechSynthesisUtterance(text.replace(/@-Zeichen/g, 'At-Zeichen').replace('@', ' ät '));
    ansage.lang = 'de-DE';
    aktiv = ansage;
    status.textContent = info;
    lesen.textContent = 'Wiedergabe stoppen';
    ansage.onend = function () { if (aktiv === ansage) ende(); };
    ansage.onerror = function () {
      if (aktiv !== ansage) return;
      ende();
      status.textContent = 'Die Wiedergabe ist fehlgeschlagen. Der Hinweis steht oben als Text.';
    };
    try { stimme.speak(ansage); } catch (e) { ansage.onerror(); }
  });
  window.addEventListener('pagehide', stop);
})();
