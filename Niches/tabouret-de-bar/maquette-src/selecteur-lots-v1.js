// Maquette jetable : sélecteur de lots injecté dans la page (rien n'est enregistré dans le thème).
(function () {
  var css = `
  .tbb{margin-top:18px}
  .tbb-titre{font-size:13px;margin:0 0 4px}
  .tbb-titre b{font-weight:700}
  #tb-form-produit .tbb-opt{position:relative;display:flex;align-items:center;gap:12px;width:100%;margin-top:10px;padding:14px 16px;border:1px solid rgba(40,28,18,.2);border-radius:4px;background:#fff;text-align:left;cursor:pointer;font:inherit;color:inherit}
  #tb-form-produit .tbb-opt[aria-checked="true"]{border:2px solid var(--noir);padding:13px 15px;background:var(--creme)}
  .tbb-rond{flex:none;display:grid;place-items:center;width:18px;height:18px;border:1.5px solid var(--noir);border-radius:50%}
  .tbb-opt[aria-checked="true"] .tbb-rond::after{content:"";width:10px;height:10px;border-radius:50%;background:var(--noir)}
  .tbb-q{flex:1;min-width:0}
  .tbb-q b{font-size:15px;font-weight:700}
  .tbb-q small{display:block;margin-top:2px;font-size:12.5px;color:var(--gris)}
  .tbb-badge{display:inline-block;margin-left:8px;padding:2px 7px;border-radius:3px;background:#315e49;color:#fff;font-size:11.5px;font-weight:700;line-height:1.4;vertical-align:2px}
  .tbb-p{flex:none;text-align:right}
  .tbb-p b{display:block;font-size:15px;font-weight:700}
  .tbb-p s{display:block;margin-top:2px;font-size:12.5px;color:var(--gris)}
  .tbb-chip{position:absolute;top:-9px;left:14px;padding:2px 8px;border-radius:2px;background:var(--noir);color:#fff;font-size:10.5px;font-weight:600;letter-spacing:.05em;text-transform:uppercase;line-height:1.4}
  .tbb-note{display:flex;gap:6px;align-items:flex-start;margin:10px 0 0;font-size:12.5px;color:var(--gris)}
  .tbb-note svg{flex:none;margin-top:2px}`;
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var eur = function (x) { return x.toLocaleString('fr-FR', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + ' €'; };
  var prix = parseFloat(document.getElementById('prix-haut').textContent.replace(/[^\d,]/g, '').replace(',', '.'));
  var lot = 2; // fiche « Lot de 2 »
  var paliers = [
    { n: 1, remise: 0 },
    { n: 2, remise: 0.10, chip: 'Pour un îlot de 4 places' },
    { n: 3, remise: 0.15 }
  ];
  var html = '<div class="tbb" role="radiogroup" aria-label="Combien de tabourets ?"><p class="tbb-titre"><b>Combien de tabourets ?</b></p>';
  paliers.forEach(function (p, i) {
    var plein = prix * p.n, total = Math.round(plein * (1 - p.remise) * 100) / 100, nb = p.n * lot;
    html += '<button type="button" class="tbb-opt" role="radio" aria-checked="' + (i === 0) + '" data-total="' + total + '">' +
      (p.chip ? '<span class="tbb-chip">' + p.chip + '</span>' : '') +
      '<span class="tbb-rond"></span>' +
      '<span class="tbb-q"><b>' + nb + ' tabourets</b>' + (p.remise ? '<span class="tbb-badge">−' + Math.round(p.remise * 100) + ' %</span>' : '') +
      '<small>' + (p.n === 1 ? '1 lot de 2' : p.n + ' lots de 2') + ' · ' + eur(total / nb) + ' le tabouret</small></span>' +
      '<span class="tbb-p"><b>' + eur(total) + '</b>' + (p.remise ? '<s>' + eur(plein) + '</s>' : '') + '</span></button>';
  });
  html += '<p class="tbb-note"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>La remise s\'applique seule dans le panier, même si vous mélangez deux modèles.</p></div>';
  var conseil = document.querySelector('#tb-form-produit .conseil');
  conseil.insertAdjacentHTML('beforebegin', html);
  var maj = function (b) {
    document.querySelectorAll('.tbb-opt').forEach(function (x) { x.setAttribute('aria-checked', x === b); });
    var t = eur(parseFloat(b.dataset.total));
    var s = document.getElementById('prix-btn'); if (s) s.textContent = t;
    var h = document.getElementById('prix-haut'); if (h) h.textContent = t;
  };
  document.querySelectorAll('.tbb-opt').forEach(function (b) { b.addEventListener('click', function () { maj(b); }); });
  window.tbbChoisir = function (i) { maj(document.querySelectorAll('.tbb-opt')[i]); };
})();
