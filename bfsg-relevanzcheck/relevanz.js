/* Die Auswahl bleibt ausschließlich im Formular. Ohne Skript sind alle Fälle lesbar. */
(function () {
  'use strict';
  const form = document.getElementById('rc-form');
  const result = document.getElementById('rc-result');
  const fields = Array.from(form.querySelectorAll('fieldset'));
  const progress = form.querySelector('.rc-steps');
  const next = document.getElementById('rc-next');
  const back = document.getElementById('rc-back');
  const error = document.getElementById('rc-error');
  const heading = document.getElementById('rc-out');
  const summary = document.getElementById('rc-summary');
  let step = 0;
  const answer = i => fields[i].querySelector('input:checked')?.value;
  function decision(i, value) {
    if (!value) return null;
    if (value === 'offen') return 'offen';
    if (value === 'nein') return i === 0 ? 'ausserhalb' : 'relevant';
    return i === 2 ? 'klein' : null;
  }
  function update() {
    error.textContent = '';
    next.textContent = decision(step, answer(step)) || step === 2 ? 'Ergebnis anzeigen' : 'Weiter';
  }
  function show(i, focus = true) {
    step = i;
    result.hidden = true;
    form.hidden = false;
    fields.forEach((f, n) => { f.hidden = n !== i; });
    Array.from(progress.children).forEach((el, n) => el.classList.toggle('aktiv', n <= i));
    back.hidden = i === 0;
    update();
    if (focus) fields[i].querySelector('legend').focus();
  }
  function finish(key) {
    const chosen = result.querySelector('[data-case="' + key + '"]');
    result.querySelectorAll('[data-case]').forEach(el => { el.hidden = el !== chosen; });
    heading.textContent = chosen.querySelector('h4').textContent;
    chosen.querySelector('h4').hidden = true;
    if (key === 'offen') {
      document.getElementById('rc-why').textContent = [
        'Klären Sie, ob Ihr Angebot Privatpersonen gezielt auf einen Vertragsabschluss hinführt. Dazu können auch einzelne Buchungs- oder Antragsschritte zählen.',
        'Klären Sie zuerst, wie viele Personen für Ihr Unternehmen anzurechnen sind. Davon hängt die mögliche Ausnahme ab.',
        'Prüfen Sie Umsatz und Bilanzsumme im Jahresabschluss. Liegt einer der beiden Werte bei höchstens zwei Millionen Euro, kommt die Ausnahme infrage.'
      ][step];
    }
    const list = document.createElement('dl');
    ['Online-Vertrag mit Privatpersonen', 'Weniger als zehn Beschäftigte', 'Mindestens ein Wert bis 2 Mio. €'].slice(0, step+1).forEach((text, i) => {
      const term = document.createElement('dt'), value = document.createElement('dd');
      term.textContent = text;
      value.textContent = { ja:'Ja', nein:'Nein', offen:'Unsicher' }[answer(i)];
      list.append(term, value);
    });
    summary.replaceChildren(list);
    form.hidden = true;
    result.hidden = false;
    heading.focus();
  }
  form.addEventListener('change', update);
  form.addEventListener('submit', event => {
    event.preventDefault();
    const value = answer(step);
    if (!value) {
      error.textContent = 'Bitte wählen Sie eine Antwort aus.';
      fields[step].querySelector('input').focus();
      return;
    }
    const key = decision(step, value);
    if (key) finish(key); else show(step+1);
  });
  back.addEventListener('click', () => show(Math.max(0,step-1)));
  document.getElementById('rc-edit').addEventListener('click', () => show(step));
  document.getElementById('rc-reset').addEventListener('click', () => { form.reset(); summary.replaceChildren(); show(0); });
  document.getElementById('rc-print').addEventListener('click', () => window.print());
  document.querySelectorAll('.rc-actions').forEach(el => { el.hidden = false; });
  progress.hidden = false;
  show(0,false);
})();
