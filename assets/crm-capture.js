/* Sends website form submissions into the CRM (Supabase) before the normal
   Netlify Forms submission. If the CRM can't be reached within 4 seconds the
   form still submits to Netlify as usual, so no lead is ever lost. */
(function () {
  var cfg = window.CRM_CONFIG || {};
  if (!cfg.url || !cfg.key) return;
  var SKIP = { 'form-name': 1, company: 1, 'bot-field': 1 };
  var CORE = ['first_name', 'last_name', 'email', 'phone', 'address'];

  function typeFor(form, f) {
    if (form === 'home-value') return 'Seller';
    if (form === 'pre-approval') return 'Buyer';
    if (form === 'power-of-sale-list') return f.looking_for === 'A home to live in' ? 'Buyer' : 'Investor';
    if (form === 'all-in-one-analysis' || form === 'offset-numbers') return 'Mortgage';
    if (form === 'renewal-review') return 'Renewal';
    var s = f.service || '';
    if (/sell/i.test(s)) return 'Seller';
    if (/pre-?approv/i.test(s)) return 'Buyer';
    if (/mortgage/i.test(s)) return 'Mortgage';
    return 'Lead';
  }

  document.addEventListener('submit', function (e) {
    var form = e.target;
    if (!form || !form.matches || !form.matches('form[data-netlify]') || e.defaultPrevented) return;
    if (form.dataset.crmSent) return;
    var hp = form.querySelector('[name=company]');
    if (hp && hp.value) return; // bot: let Netlify's honeypot handle it

    e.preventDefault();
    var p = { form: form.getAttribute('name') || 'website' }, fields = {}, norm = {};
    new FormData(form).forEach(function (v, k) {
      if (SKIP[k] || typeof v !== 'string') return;
      v = v.trim(); if (!v) return;
      var n = k.toLowerCase().replace(/-/g, '_');
      if (CORE.indexOf(n) >= 0) p[n] = v;
      fields[k] = fields[k] ? fields[k] + ', ' + v : v; norm[n] = fields[k];
    });
    p.fields = fields;
    p.type = typeFor(p.form, norm);
    p.tags = [];
    if (norm.first_time_home_buyer) p.tags.push('First-time buyer');
    if (p.form === 'pre-approval') p.tags.push('Pre-approval');
    if (p.form === 'power-of-sale-list') p.tags.push('POS list');
    if (norm.needs_financing) p.tags.push('Needs financing');
    if (p.form === 'all-in-one-analysis') p.tags.push('All-in-One');
    if (p.form === 'offset-numbers') p.tags.push('OFFSET');
    if (norm.email_consent) {
      p.consent_email = true;
      var fine = form.querySelector('.consent-fine'), lbl = form.querySelector('.consent span');
      p.consent_text = ((lbl ? lbl.textContent : '') + ' ' + (fine ? fine.textContent : '')).replace(/\s+/g, ' ').trim();
      p.consent_page = location.href.split('?')[0];
    }

    var sent = false;
    function go() {
      if (sent) return; sent = true;
      form.dataset.crmSent = '1';
      HTMLFormElement.prototype.submit.call(form);
    }
    var ctrl = window.AbortController ? new AbortController() : null;
    setTimeout(function () { if (ctrl) ctrl.abort(); go(); }, 4000);
    var headers = { 'Content-Type': 'application/json', apikey: cfg.key };
    if (/^eyJ/.test(cfg.key)) headers.Authorization = 'Bearer ' + cfg.key; // legacy anon key
    try {
      fetch(cfg.url.replace(/\/$/, '') + '/rest/v1/rpc/capture_lead', {
        method: 'POST', headers: headers, body: JSON.stringify({ p: p }), signal: ctrl ? ctrl.signal : undefined
      }).then(go, go);
    } catch (err) { go(); }
  });
})();
