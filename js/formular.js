/* Das Anfrageformular auf allywerk.de/kontakt/

   Die Seite liegt bei GitHub Pages und kann selbst nichts entgegen-
   nehmen. Das übernimmt ein Cloudflare Worker, so wie beim Kurzcheck.
   Seine Adresse steht unten in DIENST.

   **Solange DIENST leer ist, sagt das Formular das ehrlich** und nennt
   die E-Mail-Adresse, statt stumm zu scheitern. Dieselbe Regel wie in
   js/kurzcheck.js: Ein Knopf, der nichts tut und nichts sagt, ist
   schlimmer als gar kein Knopf.

   **Geprüft wird von Hand, nicht vom Browser.** Das Formular trägt
   `novalidate`, weil die eingebauten Meldungen auf Englisch kommen
   können, nach wenigen Sekunden verschwinden und von Screenreadern
   uneinheitlich vorgelesen werden. Stattdessen: eine Sammelmeldung
   über dem Formular, die den Fokus bekommt, und an jedem Feld die
   Meldung im Klartext (WCAG 3.3.1, 3.3.3). */
(function () {
  var DIENST = 'https://fancy-snowflake-532e.shrill-wind-658d.workers.dev/';

  var form = document.getElementById('anfrage');
  if (!form) return;

  var thema = form.elements.namedItem('thema');
  var params = new URLSearchParams(location.search);
  var upload = document.getElementById('bericht');
  var status = document.getElementById('bericht-status');
  var nachricht = document.getElementById('nachricht');
  var paket = params.get('thema');
  var fehler = 'Bitte wählen Sie eine Kurzcheck-PDF bis 2 MB aus.';
  function mitPdf() { return /– (Detail-Check|Umsetzung)$/.test(thema.value); }
  if (paket === 'detail-check' || paket === 'umsetzung') {
    Array.from(thema.options).forEach(function (option) {
      if (option.textContent.toLowerCase().endsWith(paket)) option.selected = true;
    });
  }
  function umstellen() {
    var aktiv = mitPdf();
    document.getElementById('bericht-feld').hidden = !aktiv;
    upload.disabled = !aktiv;
    upload.required = aktiv;
    nachricht.required = !aktiv;
    document.getElementById('nachricht-pflicht').hidden = aktiv;
    document.getElementById('freiwillig').hidden = !aktiv;
  }
  thema.addEventListener('change', function () {
    umstellen();
    feldFehler({id:'bericht'}, '');
    feldFehler({id:'nachricht'}, '');
    sammelZeigen([]);
  });
  umstellen();
  if (mitPdf() && params.has('bericht')) {
    try {
      var daten = JSON.parse(sessionStorage.getItem('allywerk-bericht'));
      if (daten && daten.id === params.get('bericht')) {
        sessionStorage.removeItem('allywerk-bericht');
        if (Date.now() - daten.zeit < 600000) {
          var bytes = Uint8Array.from(atob(daten.pdf), function (c) { return c.charCodeAt(0); });
          var transfer = new DataTransfer();
          transfer.items.add(new File([bytes], daten.name, {type:'application/pdf'}));
          upload.files = transfer.files;
        }
      }
    } catch (e) { /* Datei kann auch von Hand gewählt werden. */ }
    status.textContent = upload.files.length ? 'PDF aus dem Kurzcheck übernommen.' : 'Bitte wählen Sie die gespeicherte PDF aus.';
    params.delete('bericht');
    history.replaceState(null, '', location.pathname + '?' + params + location.hash);
  }
  upload.addEventListener('change', function () { status.textContent = ''; });
  async function lesePdf(file) {
    var bytes = new Uint8Array(await file.arrayBuffer());
    if (String.fromCharCode(...bytes.slice(0,5)) !== '%PDF-' ||
        !String.fromCharCode(...bytes.slice(-1024)).includes('%%EOF')) return null;
    var str = '';
    for (var i=0; i<bytes.length; i+=8192) str += String.fromCharCode(...bytes.subarray(i,i+8192));
    return btoa(str);
  }

  var knopf = document.getElementById('sendeknopf');
  var stand = document.getElementById('anfrage-stand');
  var sammel = document.getElementById('anfrage-sammel');
  var POST = 'info@allywerk.de';

  /* Jede Regel nennt ihr Feld, ihre Prüfung und ihren Satz. Der Satz
     steht im Klartext da und sagt, was zu tun ist - nicht nur, dass
     etwas falsch ist. */
  var REGELN = [
    { id: 'epost', wort: 'E-Mail',
      pruef: function (w) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(w); },
      satz: 'Bitte tragen Sie eine E-Mail-Adresse ein, an die wir antworten können.' },
    { id: 'bericht', wort: 'Kurzcheck-PDF', satz: fehler,
      pruef: function () {
        var f = upload.files[0];
        return !mitPdf() || !!(f && f.size && f.size <= 2000000 && /\.pdf$/i.test(f.name));
      } },
    { id: 'nachricht', wort: 'Ihre Nachricht',
      pruef: function (w) { return mitPdf() || w.length >= 2; },
      satz: 'Bitte schreiben Sie uns kurz, worum es geht.' },
    { id: 'einwilligung', wort: 'Einwilligung', haken: true,
      pruef: function (_, e) { return e.checked; },
      satz: 'Ohne Ihre Einwilligung dürfen wir die Angaben nicht verarbeiten.' }
  ];

  function melde(text, art) {
    stand.textContent = text;
    stand.className = 'anfrage__stand' + (art ? ' anfrage__stand--' + art : '');
  }

  function feldFehler(regel, text) {
    var e = document.getElementById(regel.id);
    var m = document.getElementById(regel.id + '-fehler');
    if (m) m.textContent = text;
    e.setAttribute('aria-invalid', text ? 'true' : 'false');
    var kasten = e.closest('.feld');
    if (kasten) kasten.classList.toggle('feld--falsch', !!text);
  }

  function pruefen() {
    var offen = [];
    REGELN.forEach(function (r) {
      var e = document.getElementById(r.id);
      var wert = (e.value || '').trim();
      if (r.pruef(wert, e)) { feldFehler(r, ''); }
      else { feldFehler(r, r.satz); offen.push(r); }
    });
    return offen;
  }

  /* Die Sammelmeldung verweist auf die Felder. Ein Klick darauf setzt
     den Fokus dorthin - wer mit der Tastatur kommt, muss sonst raten,
     wo das Feld steht. */
  function sammelZeigen(offen) {
    sammel.textContent = '';
    if (!offen.length) { sammel.hidden = true; return; }
    var t = document.createElement('p');
    t.className = 'anfrage__sammel-titel';
    t.textContent = offen.length === 1
      ? 'Ein Feld fehlt noch:'
      : offen.length + ' Felder fehlen noch:';
    var ul = document.createElement('ul');
    offen.forEach(function (r) {
      var li = document.createElement('li');
      var a = document.createElement('a');
      a.href = '#' + r.id;
      a.textContent = r.wort + ' – ' + r.satz;
      a.addEventListener('click', function (ev) {
        ev.preventDefault();
        document.getElementById(r.id).focus();
      });
      li.appendChild(a); ul.appendChild(li);
    });
    sammel.appendChild(t); sammel.appendChild(ul);
    sammel.hidden = false;
    sammel.focus();
  }

  // Ist ein Feld einmal bemängelt worden, verschwindet die Meldung,
  // sobald es stimmt - nicht erst beim nächsten Absenden.
  REGELN.forEach(function (r) {
    var e = document.getElementById(r.id);
    if (!e) return;
    e.addEventListener('input', function () {
      if (e.getAttribute('aria-invalid') === 'true' && r.pruef((e.value || '').trim(), e)) {
        feldFehler(r, '');
      }
    });
    if (r.haken) e.addEventListener('change', function () {
      if (r.pruef('', e)) feldFehler(r, '');
    });
  });

  form.addEventListener('submit', async function (ev) {
    ev.preventDefault();
    var offen = pruefen();
    if (offen.length) { melde(''); sammelZeigen(offen); return; }
    sammelZeigen([]);

    if (!DIENST) {
      melde('Der Versand ist noch nicht verbunden. Schreiben Sie uns bitte direkt an ' +
            POST + ' – wir antworten genauso schnell.', 'fehler');
      return;
    }

    knopf.disabled = true;
    melde('Ihre Anfrage wird gesendet.');

    var pdf;
    var datei = mitPdf() && upload.files[0];
    if (datei) {
      try { pdf = await lesePdf(datei); } catch (e) { pdf = null; }
      if (!pdf) {
        knopf.disabled = false;
        melde('');
        feldFehler({id:'bericht'}, fehler);
        sammelZeigen([{id:'bericht', wort:'Kurzcheck-PDF', satz:fehler}]);
        return;
      }
      try {
        var support = await fetch(DIENST + 'pdf-status', {cache:'no-store'});
        if (!support.ok || !(await support.json()).pdf) throw new Error();
      } catch (e) {
        knopf.disabled = false;
        melde('Der PDF-Versand ist derzeit nicht verfügbar. Es wurde nichts gesendet. Bitte schicken Sie Ihre PDF an ' + POST + '.', 'fehler');
        return;
      }
    }
    if ((mitPdf() && upload.files[0]) !== datei) {
      knopf.disabled = false;
      melde('Ihre Auswahl hat sich geändert. Bitte prüfen Sie die Angaben und senden Sie erneut.', 'fehler');
      return;
    }
    fetch(DIENST, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        pdf: pdf,
        vorname: document.getElementById('vorname').value.trim(),
        nachname: document.getElementById('nachname').value.trim(),
        epost: document.getElementById('epost').value.trim(),
        firma: document.getElementById('firma').value.trim(),
        thema: document.getElementById('thema').value,
        nachricht: document.getElementById('nachricht').value.trim()
      })
    })
      .then(function (r) { return r.json().then(function (d) { return { ok: r.ok, d: d }; }); })
      .then(function (a) {
        knopf.disabled = false;
        if (!a.ok || a.d.fehler) {
          melde((a.d && a.d.fehler) ||
                'Das hat nicht geklappt. Schreiben Sie uns bitte an ' + POST + '.', 'fehler');
          return;
        }
        if (pdf && !a.d.anhang) {
          melde('Der PDF-Anhang wurde nicht bestätigt. Bitte wenden Sie sich an ' + POST + '.', 'fehler');
          return;
        }
        form.reset();
        status.textContent = '';
        umstellen();
        melde('Danke – Ihre Anfrage ist angekommen. Wir melden uns.', 'gut');
      })
      .catch(function () {
        knopf.disabled = false;
        melde('Der Versand war nicht erreichbar. Schreiben Sie uns bitte an ' + POST + '.', 'fehler');
      });
  });
})();
