/* tdnp-panier.js — panier latéral Tildane (Raji 17/11), repris du panier de la boutique tabourets
   (assets/tdnp-pavane.js, lui-même calqué sur maisonpavane.com). Chargé en defer par layout/theme.liquid.
   Sans JavaScript, tout marche quand même : l'icône panier et « Ajouter au panier » mènent à la page /cart. */
(function () {
  'use strict';

  var reduit = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var RACINE = (window.Shopify && Shopify.routes && Shopify.routes.root) || '/';
  var COURBE_APPARITION = 'cubic-bezier(0,0,.3,1)';
  var ROUE = '<span class="tdnp-roue" aria-hidden="true"><svg viewBox="0 0 66 66"><circle cx="33" cy="33" r="30"/></svg></span>';

  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function deuxImages(fn) { requestAnimationFrame(function () { requestAnimationFrame(fn); }); }

  /* ---------- Verrou du défilement (panier ou menu ouvert) ---------- */
  var verrous = 0;
  function verrou(on) {
    verrous = Math.max(0, verrous + (on ? 1 : -1));
    var html = document.documentElement;
    if (verrous > 0 && html.style.overflow !== 'hidden') {
      var barre = window.innerWidth - html.clientWidth;
      html.style.overflow = 'hidden';
      if (barre > 0) document.body.style.paddingRight = barre + 'px';
    } else if (verrous === 0) {
      html.style.overflow = '';
      document.body.style.paddingRight = '';
    }
  }

  /* ---------- Focus gardé dans une fenêtre ouverte ---------- */
  function focusables(boite) {
    return $$('a[href], button:not([disabled]), input:not([disabled]):not([type=hidden]), select, textarea, [tabindex]:not([tabindex="-1"])', boite)
      .filter(function (e) { return e.offsetParent !== null || e === document.activeElement; });
  }
  function garderFocus(e, boite) {
    if (e.key !== 'Tab') return;
    var f = focusables(boite);
    if (!f.length) { e.preventDefault(); return; }
    var premier = f[0], dernier = f[f.length - 1];
    if (e.shiftKey && (document.activeElement === premier || !boite.contains(document.activeElement))) { e.preventDefault(); dernier.focus(); }
    else if (!e.shiftKey && document.activeElement === dernier) { e.preventDefault(); premier.focus(); }
  }

  /* ================= Panier latéral ================= */
  var panier = $('#tdnp-panier');
  var focusAvantPanier = null;

  function panierOuvert() { return panier && panier.classList.contains('actif'); }

  function ouvrirPanier() {
    if (!panier || panierOuvert()) return;
    focusAvantPanier = document.activeElement;
    panier.hidden = false;
    verrou(true);
    deuxImages(function () {
      panier.classList.add('actif');
      var boite = $('.tdnp-tp-in', panier);
      if (boite) boite.focus({ preventScroll: true });
    });
  }

  function fermerPanier() {
    if (!panierOuvert()) return;
    fermerCode(true);
    panier.classList.remove('actif');
    verrou(false);
    setTimeout(function () { if (!panier.classList.contains('actif')) panier.hidden = true; }, 800);
    if (focusAvantPanier && focusAvantPanier.focus) focusAvantPanier.focus({ preventScroll: true });
  }

  function sectionsDemandees() {
    var s = ['tdnp-panier'];
    var page = $('[data-tdnp-section]');
    if (page) s.push(page.getAttribute('data-tdnp-section'));
    return s;
  }

  function remplacer(idOuSel, html, selDansHtml) {
    if (!html) return;
    var doc = new DOMParser().parseFromString(html, 'text/html');
    var neuf = doc.querySelector(selDansHtml);
    var vieux = $(idOuSel);
    if (neuf && vieux) vieux.replaceWith(neuf);
  }

  function appliquerSections(sections) {
    if (!sections) return;
    remplacer('#tdnp-panier-contenu', sections['tdnp-panier'], '#tdnp-panier-contenu');
    var page = $('[data-tdnp-section]');
    if (page) {
      var id = page.getAttribute('data-tdnp-section');
      remplacer('[data-tdnp-section]', sections[id], '[data-tdnp-section]');
    }
    majPastille();
  }

  function majPastille() {
    var zone = $('#tdnp-panier-contenu');
    var lien = $('header a[href="' + RACINE + 'cart"][aria-label^="Panier"]');
    if (!zone || !lien) return;
    var n = parseInt(zone.getAttribute('data-tdnp-nb') || '0', 10);
    lien.setAttribute('aria-label', 'Panier (' + n + ')');
    var p = $('.tdn-header__bulle', lien);
    if (n > 0 && !p) { p = document.createElement('span'); p.className = 'tdn-header__bulle'; lien.appendChild(p); }
    if (p) { if (n > 0) p.textContent = n; else p.parentNode.removeChild(p); }
  }

  function envoyer(chemin, corps) {
    var opts = { method: 'POST', headers: { Accept: 'application/json', 'X-Requested-With': 'XMLHttpRequest' } };
    if (corps instanceof FormData) opts.body = corps;
    else { opts.headers['Content-Type'] = 'application/json'; opts.body = JSON.stringify(corps); }
    return fetch(RACINE + chemin, opts).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, j: j }; });
    });
  }

  /* ---------- Cadeaux offerts (Raji 23/11) ----------
     window.tdnCadeaux (sections/tdnp-panier.liquid) : { ardoise: id produit, cadeaux: [{ v: id variante, des: nb d'ardoises }] }.
     Après chaque ajout ou changement de quantité, et au chargement : on lit /cart.js, on compte les ardoises et on met
     chaque cadeau à 1 (si le palier est atteint) ou à 0, en une seule requête cart/update.js. Renvoie les sections à afficher. */
  function cadeauxExpires() {
    return !window.tdnOffreCadeauxActive || !window.tdnOffreCadeauxActive();
  }
  /* 23/11 : le panier doit apparaître COMPLET d'un coup (ardoise + cadeaux). On lit le nombre d'ardoises et les cadeaux
     présents directement dans le rendu renvoyé par l'ajout (data-tdnp-nb, data-tdnp-cadeau) : pas de lecture de /cart.js,
     puis une seule requête pour les cadeaux, et un seul affichage à la fin. Renvoie {} si rien à changer, null si illisible. */
  function cadeauxDepuisSections(sections) {
    var cfg = window.tdnCadeaux;
    if (!cfg || !cfg.cadeaux || !sections || !sections['tdnp-panier']) return null;
    var doc = new DOMParser().parseFromString(sections['tdnp-panier'], 'text/html');
    var z = doc.querySelector('#tdnp-panier-contenu'); if (!z) return null;
    /* 02/12 : les cadeaux se comptent sur les ardoises seules (data-tdnp-ardoises), pas sur la ligne « 7 feutres ». */
    var n = parseInt(z.getAttribute('data-tdnp-ardoises') || z.getAttribute('data-tdnp-nb') || '0', 10), presents = {}, expire = cadeauxExpires(), maj = {};
    doc.querySelectorAll('[data-tdnp-cadeau]').forEach(function (e) {
      var v = e.getAttribute('data-tdnp-cadeau'); presents[v] = (presents[v] || 0) + parseInt(e.getAttribute('data-tdnp-cadeau-qte') || '1', 10);
    });
    /* « 7 feutres » sans ardoise dans le panier : retirés (pas de commande de feutres seuls). */
    if (n < 1) doc.querySelectorAll('[data-tdnp-feutres]').forEach(function (e) { maj[e.getAttribute('data-tdnp-feutres')] = 0; });
    cfg.cadeaux.forEach(function (c) {
      if (!c.v) return;
      var voulu = !expire && n >= c.des ? 1 : 0;
      if ((presents[String(c.v)] || 0) !== voulu) maj[c.v] = voulu;
    });
    return maj;
  }
  function majCadeaux(maj, sections) {
    return fetchSansSuivi()(location.origin + RACINE + 'cart/update.js', {
      method: 'POST', credentials: 'same-origin',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json', 'X-Requested-With': 'XMLHttpRequest' },
      body: JSON.stringify({ updates: maj, sections: sectionsDemandees(), sections_url: location.pathname })
    }).then(function (r) { return r.json().then(function (j) { return r.ok && j.sections ? j.sections : sections; }); })
      .catch(function () { return sections; });
  }
  var fileCadeaux = Promise.resolve();
  function planifierCadeaux(action) {
    var resultat = fileCadeaux.then(action);
    fileCadeaux = resultat.catch(function () {});
    return resultat;
  }
  function finaliser(sections) {
    return planifierCadeaux(function () {
      // Relire le panier si la validité a changé pendant l’ajout ou la synchronisation.
      if (cadeauxExpires()) return synchroCadeaux(sections);
      var maj = cadeauxDepuisSections(sections);
      if (maj === null) return synchroCadeaux(sections);
      return Object.keys(maj).length ? majCadeaux(maj, sections) : sections;
    });
  }

  function cadeauxVoulus(cart, cadeauxActifs) {
    var cfg = window.tdnCadeaux;
    if (!cfg || !cfg.ardoise || !cfg.cadeaux) return null;
    var n = 0;
    cart.items.forEach(function (i) { if (i.product_id === cfg.ardoise) n += i.quantity; });
    var expire = cadeauxActifs === false || cadeauxExpires();
    var maj = {}, change = false;
    cfg.cadeaux.forEach(function (c) {
      if (!c.v) return;
      var voulu = !expire && n >= c.des ? 1 : 0;
      var actuel = cart.items.reduce(function (s, i) { return i.variant_id === c.v ? s + i.quantity : s; }, 0);
      if (actuel !== voulu) { maj[c.v] = voulu; change = true; }
    });
    if (n < 1 && cfg.feutres) cart.items.forEach(function (i) { if (i.variant_id === cfg.feutres) { maj[i.variant_id] = 0; change = true; } });
    return change ? maj : null;
  }
  /* Les cadeaux passent par le fetch d'une iframe vide (même origine, mêmes cookies) : Shopify écoute le fetch de la
     page et émettait un product_added_to_cart par cadeau, donc 3 AddToCart Meta pour 1 ajout de 2 ardoises
     (mesuré le 23/11 sur monorail). Ainsi, seul l'ajout de l'ardoise est compté. */
  var fetchCadeaux = null;
  function fetchSansSuivi() {
    if (fetchCadeaux) return fetchCadeaux;
    try {
      var f = document.createElement('iframe');
      f.hidden = true; f.setAttribute('aria-hidden', 'true'); f.tabIndex = -1;
      document.body.appendChild(f);
      fetchCadeaux = f.contentWindow.fetch.bind(f.contentWindow);
    } catch (e) { fetchCadeaux = window.fetch.bind(window); }
    return fetchCadeaux;
  }
  function synchroCadeaux(sections, obligatoire, cadeauxActifs) {
    if (!window.tdnCadeaux) return Promise.resolve(sections);
    var base = location.origin + RACINE;
    return fetch(base + 'cart.js', { headers: { Accept: 'application/json' } })
      .then(function (r) {
        if (!r.ok) throw new Error('Impossible de lire le panier.');
        return r.json();
      })
      .then(function (cart) {
        var maj = cadeauxVoulus(cart, cadeauxActifs);
        if (!maj) return sections;
        return fetchSansSuivi()(base + 'cart/update.js', {
          method: 'POST', credentials: 'same-origin',
          headers: { 'Content-Type': 'application/json', Accept: 'application/json', 'X-Requested-With': 'XMLHttpRequest' },
          body: JSON.stringify({ updates: maj, sections: sectionsDemandees(), sections_url: location.pathname })
        })
          .then(function (r) {
            if (!r.ok) throw new Error('Impossible de mettre à jour les cadeaux.');
            return r.json().then(function (j) { return j.sections || sections; });
          });
      })
      .catch(function (erreur) {
        if (obligatoire) throw erreur;
        return sections;
      });
  }

  function occupe(on) {
    [$('#tdnp-panier-contenu'), $('[data-tdnp-section]')].forEach(function (z) { if (z) z.classList.toggle('tdnp-occupe', on); });
  }

  function erreurLigne(cle, texte) {
    $$('[data-tdnp-ligne="' + cle + '"]').forEach(function (ligne) {
      var p = $('.tdnp-msg-erreur', ligne);
      if (!p) { p = document.createElement('p'); p.className = 'tdnp-msg-erreur'; p.setAttribute('role', 'alert'); ($('.tdnp-tp-infos', ligne) || ligne).appendChild(p); }
      p.textContent = texte;
    });
  }

  function changerQuantite(cle, qte) {
    if (isNaN(qte) || qte < 0) qte = 0;
    occupe(true);
    return envoyer('cart/change.js', { id: cle, quantity: qte, sections: sectionsDemandees(), sections_url: location.pathname })
      .then(function (r) {
        if (!r.ok) { occupe(false); erreurLigne(cle, r.j.description || r.j.message || 'Quantité impossible.'); return; }
        return finaliser(r.j.sections).then(function (s) { appliquerSections(s); });
      })
      .catch(function () { occupe(false); erreurLigne(cle, 'Connexion perdue, réessayez.'); });
  }

  /* Code de réduction : petite fenêtre qui monte du bas du tiroir */
  function ouvrirCode() {
    var c = $('#tdnp-tp-code');
    if (!c) return;
    c.hidden = false;
    var b = $('[data-tdnp-code-ouvrir]'); if (b) b.setAttribute('aria-expanded', 'true');
    deuxImages(function () { c.classList.add('actif'); var champ = $('input', c); if (champ) champ.focus({ preventScroll: true }); });
  }
  function fermerCode(sansFocus) {
    var c = $('#tdnp-tp-code');
    if (!c || !c.classList.contains('actif')) return;
    c.classList.remove('actif');
    var b = $('[data-tdnp-code-ouvrir]'); if (b) { b.setAttribute('aria-expanded', 'false'); if (!sansFocus) b.focus({ preventScroll: true }); }
    setTimeout(function () { if (!c.classList.contains('actif')) c.hidden = true; }, 800);
  }
  function codesActuels() { return $$('[data-tdnp-code-retirer]').map(function (b) { return b.getAttribute('data-tdnp-code-retirer'); }); }

  function appliquerCode(form) {
    var champ = form.querySelector('input[name=discount]');
    var err = $('[data-tdnp-code-erreur]', form);
    var code = (champ.value || '').trim();
    err.textContent = '';
    if (!code) { err.textContent = 'Entrez un code.'; champ.focus(); return; }
    var avant = codesActuels();
    var codes = avant.slice();
    if (codes.map(function (c) { return c.toLowerCase(); }).indexOf(code.toLowerCase()) < 0) codes.push(code);
    var btn = $('[type=submit]', form);
    charge([btn], true);
    envoyer('cart/update.js', { discount: codes.join(','), sections: sectionsDemandees(), sections_url: location.pathname })
      .then(function (r) {
        var liste = r.j.discount_codes;
        var trouve = liste && liste.filter(function (d) { return (d.code || '').toLowerCase() === code.toLowerCase(); })[0];
        if (!r.ok || (liste && (!trouve || !trouve.applicable))) {
          charge([btn], false);
          err.textContent = 'Ce code n’est pas valable pour ce panier.';
          if (r.ok) envoyer('cart/update.js', { discount: avant.join(',') });
          return;
        }
        appliquerSections(r.j.sections);
      })
      .catch(function () { charge([btn], false); err.textContent = 'Connexion perdue, réessayez.'; });
  }

  function retirerCode(code) {
    var reste = codesActuels().filter(function (c) { return c !== code; });
    occupe(true);
    envoyer('cart/update.js', { discount: reste.join(','), sections: sectionsDemandees(), sections_url: location.pathname })
      .then(function (r) { appliquerSections(r.j.sections); })
      .catch(function () { occupe(false); });
  }

  /* Roue de chargement dans le bouton (leur btn--loading) */
  function charge(boutons, on) {
    boutons.forEach(function (b) {
      if (!b) return;
      if (on) { b.classList.add('tdnp-charge'); b.setAttribute('aria-busy', 'true'); if (!$('.tdnp-roue', b)) b.insertAdjacentHTML('beforeend', ROUE); }
      else { b.classList.remove('tdnp-charge'); b.removeAttribute('aria-busy'); var r = $('.tdnp-roue', b); if (r) r.remove(); }
    });
  }

  /* 24/11 (Raji) : l'option « +7 feutres » vaut UNE fois par ajout, pas une fois par ardoise. La fiche ajoute
     n x 7 feutres (un seul AddToCart Meta), puis on passe ici UNE de ces ardoises en 14 feutres, par le fetch
     de l'iframe (fetchSansSuivi) : Shopify ne voit pas la requête, donc pas de 2e AddToCart. */
  function unePlus(base, plus, sections) {
    var b = location.origin + RACINE;
    return fetchSansSuivi()(b + 'cart.js', { headers: { Accept: 'application/json' } })
      .then(function (r) { return r.json(); })
      .then(function (cart) {
        var qBase = 0, qPlus = 0;
        cart.items.forEach(function (i) {
          if (String(i.variant_id) === String(base)) qBase += i.quantity;
          if (String(i.variant_id) === String(plus)) qPlus += i.quantity;
        });
        if (qBase < 1) return sections;
        var maj = {}; maj[base] = qBase - 1; maj[plus] = qPlus + 1;
        return fetchSansSuivi()(b + 'cart/update.js', {
          method: 'POST', credentials: 'same-origin',
          headers: { 'Content-Type': 'application/json', Accept: 'application/json', 'X-Requested-With': 'XMLHttpRequest' },
          body: JSON.stringify({ updates: maj, sections: sectionsDemandees(), sections_url: location.pathname })
        }).then(function (r) { return r.json().then(function (j) { return r.ok && j.sections ? j.sections : sections; }); });
      })
      .catch(function () { return sections; });
  }

  /* 02/12 (Raji) : « +7 feutres » = le produit « 7 feutres » (4 €) ajouté en ligne séparée, avec sa photo, une fois
     par ajout. Même passage par le fetch de l'iframe que les cadeaux : pas de 2e AddToCart Meta. */
  function ajouterFeutres(variante, sections) {
    return fetchSansSuivi()(location.origin + RACINE + 'cart/add.js', {
      method: 'POST', credentials: 'same-origin',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json', 'X-Requested-With': 'XMLHttpRequest' },
      body: JSON.stringify({ items: [{ id: +variante, quantity: 1 }], sections: sectionsDemandees(), sections_url: location.pathname })
    }).then(function (r) { return r.json().then(function (j) { return r.ok && j.sections ? j.sections : sections; }); })
      .catch(function () { return sections; });
  }

  /* Ajout au panier : on reste sur la page, la roue tourne, puis le tiroir s'ouvre (comme chez eux) */
  function ajouter(f) {
    var boutons = [f.querySelector('[type=submit]')];
    if (boutons[0] && boutons[0].classList.contains('tdnp-charge')) return;
    var ancienne = $('.tdnp-ajout-erreur', f); if (ancienne) ancienne.remove();
    charge(boutons, true);
    /* 23/11 : le tiroir s'ouvre AU CLIC, avec une roue de chargement (avant : 1,5 s d'attente, le temps de l'ajout,
       de la lecture du panier et de l'ajout des cadeaux). L'ardoise s'affiche dès l'ajout, les cadeaux juste après. */
    var zoneAttente = $('#tdnp-panier-contenu');
    if (zoneAttente) zoneAttente.classList.add('tdnp-attente');
    ouvrirPanier();
    var fd = new FormData(f);
    fd.append('sections', sectionsDemandees().join(','));
    fd.append('sections_url', location.pathname);
    envoyer('cart/add.js', fd)
      .then(function (r) {
        if (!r.ok) {
          var za = $('#tdnp-panier-contenu'); if (za) za.classList.remove('tdnp-attente');
          fermerPanier();
          var p = document.createElement('p');
          p.className = 'tdnp-msg-erreur tdnp-ajout-erreur'; p.setAttribute('role', 'alert');
          p.textContent = r.j.description || r.j.message || 'Ajout impossible pour le moment.';
          f.appendChild(p);
          return;
        }
        var plus = f.dataset && f.dataset.tdnPlus, feutres = f.dataset && f.dataset.tdnFeutres;
        return (feutres ? ajouterFeutres(feutres, r.j.sections) : plus ? unePlus(f.dataset.tdnBase, plus, r.j.sections) : Promise.resolve(r.j.sections))
          .then(finaliser).then(function (s) { appliquerSections(s); });
      })
      .catch(function () { var za = $('#tdnp-panier-contenu'); if (za) za.classList.remove('tdnp-attente'); f.submit(); })
      .then(function () { charge(boutons, false); });
  }

  /* Le clic sur « Ajouter au panier » est pris ici, avant que le formulaire parte (21/11).
     Si l'évènement submit part, Shopify compte l'ajout deux fois (submit + requête) et le pixel
     Meta reçoit 2 AddToCart pour 1 ajout. Mesuré le 21/11 : clic = 2, requête seule = 1. */
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('form[action*="/cart/add"] [type=submit]');
    if (!b || !panier) return;
    var f = b.form || b.closest('form');
    if (!f || (f.checkValidity && !f.checkValidity())) return;
    e.preventDefault();
    ajouter(f);
  }, true);

  var paiementsConfirmes = new WeakSet();
  document.addEventListener('submit', function (e) {
    var f = e.target;
    var bouton = e.submitter;
    if (bouton && bouton.name === 'checkout' && f.getAttribute('action') === RACINE + 'cart' &&
        window.tdnCadeaux && cadeauxExpires() && !paiementsConfirmes.has(f)) {
      e.preventDefault();
      if (bouton.getAttribute('aria-busy') === 'true') return;
      charge([bouton], true);
      var zonePaiement = f.closest('#tdnp-panier') ? '#tdnp-panier' : '[data-tdnp-section]';
      var message = $('[data-tdnp-cadeaux-erreur]', f);
      if (message) message.remove();
      planifierCadeaux(function () { return synchroCadeaux(null, true, false); })
        .then(function () {
          var prochain = f.isConnected ? bouton : $(zonePaiement + ' form button[name="checkout"]');
          if (!prochain || !prochain.form) return;
          var formulaire = prochain.form;
          paiementsConfirmes.add(formulaire);
          try { formulaire.requestSubmit(prochain); }
          finally { paiementsConfirmes.delete(formulaire); }
        })
        .catch(function () {
          var erreur = document.createElement('p');
          erreur.className = 'tdnp-msg-erreur';
          erreur.setAttribute('data-tdnp-cadeaux-erreur', '');
          erreur.setAttribute('role', 'alert');
          erreur.textContent = 'Impossible de mettre à jour les cadeaux. Réessayez.';
          var cible = f.isConnected ? f : $(zonePaiement + ' form');
          if (cible) cible.appendChild(erreur);
        })
        .finally(function () { charge([bouton], false); });
      return;
    }
    if (f.matches('[data-tdnp-code-form]')) { e.preventDefault(); appliquerCode(f); return; }
    if (!panier || !f.matches('form[action*="/cart/add"]')) return;
    e.preventDefault();
    ajouter(f);
  });

  document.addEventListener('click', function (e) {
    var t = e.target;
    var c;
    if ((c = t.closest('header a[href="' + RACINE + 'cart"][aria-label^="Panier"]')) && panier) { e.preventDefault(); ouvrirPanier(); return; }
    if (t.closest('[data-tdnp-panier-fermer]')) { e.preventDefault(); fermerPanier(); return; }
    if (t.closest('[data-tdnp-code-ouvrir]')) { e.preventDefault(); ouvrirCode(); return; }
    if (t.closest('[data-tdnp-code-fermer]')) { e.preventDefault(); fermerCode(); return; }
    if ((c = t.closest('[data-tdnp-code-retirer]'))) { e.preventDefault(); retirerCode(c.getAttribute('data-tdnp-code-retirer')); return; }
    if ((c = t.closest('button[data-tdnp-cle][data-tdnp-qte]'))) { e.preventDefault(); changerQuantite(c.getAttribute('data-tdnp-cle'), parseInt(c.getAttribute('data-tdnp-qte'), 10)); }
  });

  document.addEventListener('change', function (e) {
    var i = e.target;
    if (i.matches && i.matches('input[data-tdnp-cle]')) changerQuantite(i.getAttribute('data-tdnp-cle'), parseInt(i.value, 10));
  });

  // Garde le retrait en file même si le cycle a repris avant la réponse Shopify.
  window.tdnPanierSynchro = function (cadeauxActifs) {
    return planifierCadeaux(function () {
      return synchroCadeaux(null, false, cadeauxActifs).then(function (s) { if (s) appliquerSections(s); });
    });
  };
  if (window.tdnCadeaux && window.tdnCadeaux.nb > 0) window.tdnPanierSynchro();

  document.addEventListener('keydown', function (e) {
    if (panierOuvert()) {
      var code = $('#tdnp-tp-code');
      var dansCode = code && code.classList.contains('actif');
      if (e.key === 'Escape') { e.preventDefault(); if (dansCode) fermerCode(); else fermerPanier(); return; }
      garderFocus(e, dansCode ? $('.tdnp-tp-code-in', code) : $('.tdnp-tp-in', panier));
    }
  });
})();
