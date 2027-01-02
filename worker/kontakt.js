/* Allywerk Anfrageformular – Cloudflare Worker.

   Einzige Aufgabe: die Felder von allywerk.de/kontakt/ entgegennehmen und
   als E-Mail an info@allywerk.de weiterreichen. Es wird nichts gespeichert,
   es gibt keine Datenbank. Die Nachricht lebt genau so lange, wie der
   Versand dauert.

   Warum überhaupt ein Dienst: GitHub Pages liefert nur Dateien aus und kann
   nichts entgegennehmen. Derselbe Grund wie beim Kurzcheck.

   ── Einrichten ────────────────────────────────────────────────────────
   1. Ein Konto bei einem Mailversender anlegen. Resend ist kostenlos bis
      100 Mails am Tag: resend.com → API Keys → neuen Schlüssel erzeugen.
      Dort auch die Domain allywerk.de verifizieren, sonst landet die Mail
      im Spam.
   2. Cloudflare → Workers → Create → diesen Inhalt einfügen → Deploy.
   3. Im Worker unter Settings → Variables zwei Secrets anlegen:
         RESEND_KEY   der Schlüssel aus Schritt 1
         AN           info@allywerk.de
      Als Secret, nicht als Plaintext – ein Schlüssel im Klartext ist ein
      Schlüssel, der irgendwann woanders auftaucht.
   4. Die Adresse des Workers oben in js/formular.js bei DIENST eintragen.

   Solange Schritt 4 fehlt, sagt das Formular dem Besucher ehrlich, dass
   der Versand nicht verbunden ist, und nennt die E-Mail-Adresse.           */

const ERLAUBT = ['https://allywerk.de', 'https://www.allywerk.de'];
const VON = 'Anfrage <info@allywerk.de>';   // muss zur verifizierten Domain passen
const MAX = 5000;                                // Zeichen je Feld, danach wird gekürzt

export default {
  async fetch(anfrage, umgebung) {
    const herkunft = anfrage.headers.get('Origin') || '';
    const kopf = {
      'Access-Control-Allow-Origin': ERLAUBT.includes(herkunft) ? herkunft : ERLAUBT[0],
      'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type',
      'Content-Type': 'application/json; charset=utf-8',
      'Cache-Control': 'no-store',
    };
    const raus = (daten, status = 200) =>
      new Response(JSON.stringify(daten), { status, headers: kopf });

    if (anfrage.method === 'OPTIONS') return new Response(null, { headers: kopf });
    if (anfrage.method === 'GET' && new URL(anfrage.url).pathname === '/pdf-status') {
      return raus({pdf: Boolean(umgebung.RESEND_KEY && umgebung.AN)});
    }
    if (Number(anfrage.headers.get('Content-Length')) > 2800000) return raus({fehler:'Datei zu groß.'}, 413);
    if (anfrage.method !== 'POST') return raus({ fehler: 'Nur POST.' }, 405);

    let d;
    try { d = await anfrage.json(); }
    catch { return raus({ fehler: 'Die Anfrage war nicht lesbar.' }, 400); }

    if (!d || typeof d !== 'object') return raus({fehler:'Ungültige Anfrage.'},400);
    const feld = (w) => String(w ?? '').slice(0, MAX).trim();
    const epost = feld(d.epost);
    const nachricht = feld(d.nachricht);

    // Bei beiden Kurzcheck-Leistungen ersetzt die PDF die Pflichtnachricht.
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(epost)) {
      return raus({ fehler: 'Bitte eine gültige E-Mail-Adresse angeben.' }, 400);
    }
    const paket = /^Barrierefreiheit – (Detail-Check|Umsetzung)$/.test(d.thema);
    if (paket && !d.pdf) return raus({fehler:'Bitte hängen Sie Ihre Kurzcheck-PDF an.'}, 400);
    if (d.pdf !== undefined) {
      if (!paket || !ERLAUBT.includes(herkunft) || typeof d.pdf !== 'string' || d.pdf.length > 2666668) {
        return raus({fehler:'Bitte eine Kurzcheck-PDF bis 2 MB auswählen.'},400);
      }
      let raw;
      try { raw = atob(d.pdf); } catch { raw = ''; }
      if (raw.length > 2000000 || !raw.startsWith('%PDF-') || !raw.slice(-1024).includes('%%EOF')) {
        return raus({fehler:'Ungültige PDF-Datei.'},400);
      }
    }
    if (!d.pdf && nachricht.length < 2) {
      return raus({ fehler: 'Bitte schreiben Sie kurz, worum es geht.' }, 400);
    }

    const zeilen = [
      ['Name', [feld(d.vorname), feld(d.nachname)].filter(Boolean).join(' ')],
      ['E-Mail', epost],
      ['Unternehmen', feld(d.firma)],
      ['Thema', feld(d.thema)],
    ].filter(([, w]) => w).map(([k, w]) => `${k}: ${w}`);

    const text = zeilen.join('\n') + '\n\n' + nachricht + '\n';

    if (!umgebung.RESEND_KEY || !umgebung.AN) {
      return raus({ fehler: 'Der Versand ist nicht eingerichtet.' }, 500);
    }

    const antwort = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${umgebung.RESEND_KEY}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        from: VON,
        to: [umgebung.AN],
        reply_to: epost,          // Antworten gehen direkt an den Absender
        subject: `Anfrage über allywerk.de${feld(d.thema) ? ' – ' + feld(d.thema) : ''}`,
        text,
        ...(d.pdf ? {attachments:[{filename:'Kurzcheck.pdf', content:d.pdf}]} : {}),
      }),
    }).catch(() => null);

    if (!antwort || !antwort.ok) {
      // Den Grund nicht nach außen geben – er gehört in die Worker-Logs,
      // nicht auf die Seite eines Besuchers.
      console.log('Resend', antwort?.status ?? 'nicht erreichbar');
      return raus({ fehler: 'Der Versand hat nicht geklappt. Bitte schreiben Sie an info@allywerk.de.' }, 502);
    }
    return raus({ ok: true, anhang: Boolean(d.pdf) });
  },
};
