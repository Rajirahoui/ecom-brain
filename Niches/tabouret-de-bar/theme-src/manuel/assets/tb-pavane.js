/* tb-pavane.js — panier latéral et effets calqués sur maisonpavane.com (thème Sleek 2.4.0, relevé du 2026-11-16).
   Chargé en defer par layout/tb.liquid. Sans JavaScript, tout marche quand même : l'icône panier et le
   bouton « Ajouter au panier » mènent à la page /cart, les accordéons s'ouvrent d'un coup.
   Durées et courbes reprises de leur theme.css / theme.js :
     tiroir 0,6 s cubic-bezier(.7,0,.2,1) · voile 0,8 s · apparition 0,5 s cubic-bezier(0,0,.3,1), +25 px
     grilles 0,5 s, +35 px, 0,1 s entre deux cartes · images 1,02 -> 1 en 1 s · accordéons 0,5 s cubic-bezier(.3,1,.3,1)
     bandeau : défilement auto toutes les 5 s, pause au survol. */
(function () {
  'use strict';

  var reduit = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var RACINE = (window.Shopify && Shopify.routes && Shopify.routes.root) || '/';
  var COURBE_APPARITION = 'cubic-bezier(0,0,.3,1)';
  var ROUE = '<span class="tb-roue" aria-hidden="true"><svg viewBox="0 0 66 66"><circle cx="33" cy="33" r="30"/></svg></span>';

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
  var panier = $('#tb-panier');
  var focusAvantPanier = null;

  function panierOuvert() { return panier && panier.classList.contains('actif'); }

  function ouvrirPanier() {
    if (!panier || panierOuvert()) return;
    focusAvantPanier = document.activeElement;
    panier.hidden = false;
    verrou(true);
    deuxImages(function () {
      panier.classList.add('actif');
      var boite = $('.tb-tp-in', panier);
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
    var s = ['tb-panier'];
    var page = $('[data-tb-section]');
    if (page) s.push(page.getAttribute('data-tb-section'));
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
    remplacer('#tb-panier-contenu', sections['tb-panier'], '#tb-panier-contenu');
    var page = $('[data-tb-section]');
    if (page) {
      var id = page.getAttribute('data-tb-section');
      remplacer('[data-tb-section]', sections[id], '[data-tb-section]');
    }
    majPastille();
  }

  function majPastille() {
    var zone = $('#tb-panier-contenu');
    var lien = $('.tb-hdr a.tb-panier');
    if (!zone || !lien) return;
    var n = parseInt(zone.getAttribute('data-tb-nb') || '0', 10);
    lien.setAttribute('aria-label', 'Panier, ' + n + ' article' + (n > 1 ? 's' : ''));
    var p = $('.tb-pastille', lien);
    if (n > 0 && !p) { p = document.createElement('span'); p.className = 'tb-pastille'; p.setAttribute('aria-hidden', 'true'); lien.appendChild(p); }
    if (n === 0 && p) p.remove();
  }

  function envoyer(chemin, corps) {
    var opts = { method: 'POST', headers: { Accept: 'application/json', 'X-Requested-With': 'XMLHttpRequest' } };
    if (corps instanceof FormData) opts.body = corps;
    else { opts.headers['Content-Type'] = 'application/json'; opts.body = JSON.stringify(corps); }
    return fetch(RACINE + chemin, opts).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, j: j }; });
    });
  }

  function occupe(on) {
    [$('#tb-panier-contenu'), $('[data-tb-section]')].forEach(function (z) { if (z) z.classList.toggle('tb-occupe', on); });
  }

  function erreurLigne(cle, texte) {
    $$('[data-tb-ligne="' + cle + '"]').forEach(function (ligne) {
      var p = $('.tb-msg-erreur', ligne);
      if (!p) { p = document.createElement('p'); p.className = 'tb-msg-erreur'; p.setAttribute('role', 'alert'); ($('.tb-tp-infos', ligne) || ligne).appendChild(p); }
      p.textContent = texte;
    });
  }

  function changerQuantite(cle, qte) {
    if (isNaN(qte) || qte < 0) qte = 0;
    occupe(true);
    return envoyer('cart/change.js', { id: cle, quantity: qte, sections: sectionsDemandees(), sections_url: location.pathname })
      .then(function (r) {
        if (!r.ok) { occupe(false); erreurLigne(cle, r.j.description || r.j.message || 'Quantité impossible.'); return; }
        appliquerSections(r.j.sections);
      })
      .catch(function () { occupe(false); erreurLigne(cle, 'Connexion perdue, réessayez.'); });
  }

  /* Code de réduction : petite fenêtre qui monte du bas du tiroir */
  function ouvrirCode() {
    var c = $('#tb-tp-code');
    if (!c) return;
    c.hidden = false;
    var b = $('[data-tb-code-ouvrir]'); if (b) b.setAttribute('aria-expanded', 'true');
    deuxImages(function () { c.classList.add('actif'); var champ = $('input', c); if (champ) champ.focus({ preventScroll: true }); });
  }
  function fermerCode(sansFocus) {
    var c = $('#tb-tp-code');
    if (!c || !c.classList.contains('actif')) return;
    c.classList.remove('actif');
    var b = $('[data-tb-code-ouvrir]'); if (b) { b.setAttribute('aria-expanded', 'false'); if (!sansFocus) b.focus({ preventScroll: true }); }
    setTimeout(function () { if (!c.classList.contains('actif')) c.hidden = true; }, 800);
  }
  function codesActuels() { return $$('[data-tb-code-retirer]').map(function (b) { return b.getAttribute('data-tb-code-retirer'); }); }

  function appliquerCode(form) {
    var champ = form.querySelector('input[name=discount]');
    var err = $('[data-tb-code-erreur]', form);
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
      if (on) { b.classList.add('tb-charge'); b.setAttribute('aria-busy', 'true'); if (!$('.tb-roue', b)) b.insertAdjacentHTML('beforeend', ROUE); }
      else { b.classList.remove('tb-charge'); b.removeAttribute('aria-busy'); var r = $('.tb-roue', b); if (r) r.remove(); }
    });
  }

  /* Ajout au panier : on reste sur la page, la roue tourne, puis le tiroir s'ouvre (comme chez eux) */
  document.addEventListener('submit', function (e) {
    var f = e.target;
    if (f.matches('[data-tb-code-form]')) { e.preventDefault(); appliquerCode(f); return; }
    if (!panier || !f.matches('form[action*="/cart/add"]')) return;
    e.preventDefault();
    var boutons = [f.querySelector('[type=submit]')].concat($$('.collante .btn'));
    var ancienne = $('.tb-ajout-erreur', f); if (ancienne) ancienne.remove();
    charge(boutons, true);
    var fd = new FormData(f);
    fd.append('sections', sectionsDemandees().join(','));
    fd.append('sections_url', location.pathname);
    envoyer('cart/add.js', fd)
      .then(function (r) {
        if (!r.ok) {
          var p = document.createElement('p');
          p.className = 'tb-msg-erreur tb-ajout-erreur'; p.setAttribute('role', 'alert');
          p.textContent = r.j.description || r.j.message || 'Ajout impossible pour le moment.';
          f.appendChild(p);
          return;
        }
        appliquerSections(r.j.sections);
        ouvrirPanier();
      })
      .catch(function () { f.submit(); })
      .then(function () { charge(boutons, false); });
  });

  document.addEventListener('click', function (e) {
    var t = e.target;
    var c;
    if ((c = t.closest('.tb-hdr a.tb-panier')) && panier) { e.preventDefault(); ouvrirPanier(); return; }
    if (t.closest('[data-tb-panier-fermer]')) { e.preventDefault(); fermerPanier(); return; }
    if (t.closest('[data-tb-code-ouvrir]')) { e.preventDefault(); ouvrirCode(); return; }
    if (t.closest('[data-tb-code-fermer]')) { e.preventDefault(); fermerCode(); return; }
    if ((c = t.closest('[data-tb-code-retirer]'))) { e.preventDefault(); retirerCode(c.getAttribute('data-tb-code-retirer')); return; }
    if ((c = t.closest('button[data-tb-cle][data-tb-qte]'))) { e.preventDefault(); changerQuantite(c.getAttribute('data-tb-cle'), parseInt(c.getAttribute('data-tb-qte'), 10)); }
  });

  document.addEventListener('change', function (e) {
    var i = e.target;
    if (i.matches && i.matches('input[data-tb-cle]')) changerQuantite(i.getAttribute('data-tb-cle'), parseInt(i.value, 10));
  });

  document.addEventListener('keydown', function (e) {
    if (panierOuvert()) {
      var code = $('#tb-tp-code');
      var dansCode = code && code.classList.contains('actif');
      if (e.key === 'Escape') { e.preventDefault(); if (dansCode) fermerCode(); else fermerPanier(); return; }
      garderFocus(e, dansCode ? $('.tb-tp-code-in', code) : $('.tb-tp-in', panier));
    }
  });

  /* ================= Header ================= */
  function initHeader() {
    var hdr = $('.tb-hdr');
    if (!hdr) return;
    var section = hdr.closest('.shopify-section') || hdr.parentElement;
    var annonce = $('.annonce', hdr);
    var hAnnonce = 0;
    function mesurer() { hAnnonce = annonce ? annonce.offsetHeight : 0; section.style.setProperty('--tb-hdr-top', (-hAnnonce) + 'px'); }
    mesurer();
    window.addEventListener('resize', mesurer);

    /* Ombre sous le header dès qu'on défile (leur .header-scrolled) */
    var defile = null;
    function surDefilement() {
      var d = window.scrollY > hAnnonce;
      if (d !== defile) { defile = d; document.body.classList.toggle('tb-defile', d); }
    }
    window.addEventListener('scroll', function () { requestAnimationFrame(surDefilement); }, { passive: true });
    surDefilement();

    /* Méga-menu : rang de chaque colonne pour l'arrivée en cascade */
    $$('.tb-mega', hdr).forEach(function (m) {
      $$('.tb-col, .tb-mega-tout', m).forEach(function (col, i) { col.style.setProperty('--i', i + 1); });
    });

    /* Bandeau : plusieurs messages séparés par « | » dans le réglage ; flèches + défilement toutes les 5 s */
    if (annonce) {
      var msgs = $$('.tb-msg', annonce);
      if (msgs.length > 1) {
        var actuel = 0, minuterie = null;
        var montrer = function (n, sens) {
          var ancien = msgs[actuel];
          actuel = (n + msgs.length) % msgs.length;
          ancien.style.setProperty('--tb-sens', (sens > 0 ? -40 : 40) + 'px');
          ancien.setAttribute('aria-hidden', 'true');
          var neuf = msgs[actuel];
          neuf.style.transition = 'none';
          neuf.style.setProperty('--tb-sens', (sens > 0 ? 40 : -40) + 'px');
          void neuf.offsetWidth;
          neuf.style.transition = '';
          neuf.setAttribute('aria-hidden', 'false');
        };
        var demarrer = function () { if (reduit) return; clearInterval(minuterie); minuterie = setInterval(function () { montrer(actuel + 1, 1); }, 5000); };
        $$('[data-tb-annonce]', annonce).forEach(function (b) {
          b.addEventListener('click', function () { var s = parseInt(b.getAttribute('data-tb-annonce'), 10); montrer(actuel + s, s); demarrer(); });
        });
        annonce.addEventListener('mouseenter', function () { clearInterval(minuterie); });
        annonce.addEventListener('mouseleave', demarrer);
        demarrer();
      }
    }

    /* Menu mobile : glisse depuis la gauche, voile brun */
    var tiroir = $('#tb-tiroir', hdr);
    var bouton = $('[data-tb-ouvrir]', hdr);
    var voile = $('.tb-tiroir-voile', hdr);
    if (tiroir && bouton) {
      var ouvrirMenu = function () {
        tiroir.hidden = false; if (voile) voile.hidden = false;
        bouton.setAttribute('aria-expanded', 'true');
        verrou(true);
        deuxImages(function () { tiroir.classList.add('actif'); if (voile) voile.classList.add('actif'); var f = $('[data-tb-fermer]', tiroir); if (f) f.focus({ preventScroll: true }); });
      };
      var fermerMenu = function (rendreFocus) {
        if (!tiroir.classList.contains('actif')) return;
        tiroir.classList.remove('actif'); if (voile) voile.classList.remove('actif');
        bouton.setAttribute('aria-expanded', 'false');
        verrou(false);
        setTimeout(function () { if (!tiroir.classList.contains('actif')) { tiroir.hidden = true; if (voile) voile.hidden = true; } }, 800);
        if (rendreFocus !== false) bouton.focus({ preventScroll: true });
      };
      bouton.addEventListener('click', ouvrirMenu);
      $$('[data-tb-fermer]', hdr).forEach(function (b) { b.addEventListener('click', function () { fermerMenu(); }); });
      tiroir.addEventListener('click', function (e) { if (e.target.closest('a')) fermerMenu(false); });
      document.addEventListener('keydown', function (e) {
        if (tiroir.classList.contains('actif')) {
          if (e.key === 'Escape') { fermerMenu(); return; }
          garderFocus(e, tiroir);
        }
      });
    }

    /* Échap ferme le méga-menu ouvert au clavier */
    document.addEventListener('keydown', function (e) {
      if (e.key !== 'Escape') return;
      var o = document.activeElement && document.activeElement.closest && document.activeElement.closest('.tb-nav');
      if (o) { o.classList.add('tb-ferme'); document.activeElement.blur(); setTimeout(function () { o.classList.remove('tb-ferme'); }, 300); }
    });
  }

  /* ================= Accordéons : ouverture et fermeture en douceur ================= */
  function initAccordeons() {
    if (reduit || !Element.prototype.animate) return;
    document.addEventListener('click', function (e) {
      var s = e.target.closest('summary');
      if (!s || !s.parentElement || s.parentElement.tagName !== 'DETAILS' || !s.closest('.tb')) return;
      if (e.target.closest('a')) return;
      var d = s.parentElement;
      e.preventDefault();
      var debut = d.getBoundingClientRect().height;
      if (d._tbAnim) { d._tbAnim.onfinish = null; d._tbAnim.cancel(); d._tbAnim = null; }
      var cs = getComputedStyle(d);
      var cadre = parseFloat(cs.paddingTop) + parseFloat(cs.paddingBottom) + parseFloat(cs.borderTopWidth) + parseFloat(cs.borderBottomWidth);
      var ferme = s.offsetHeight + cadre;
      d.classList.add('tb-anime');
      var fin;
      if (!d.open || d.classList.contains('tb-se-ferme')) {
        d.classList.remove('tb-se-ferme');
        d.open = true;
        fin = d.getBoundingClientRect().height;
      } else {
        d.classList.add('tb-se-ferme');
        fin = ferme;
      }
      var fermeture = d.classList.contains('tb-se-ferme');
      d.style.boxSizing = 'border-box';
      d._tbAnim = d.animate([{ height: debut + 'px' }, { height: fin + 'px' }], { duration: 500, easing: 'cubic-bezier(.3,1,.3,1)' });
      d._tbAnim.onfinish = function () {
        d._tbAnim = null;
        if (fermeture) { d.open = false; d.classList.remove('tb-se-ferme'); }
        d.classList.remove('tb-anime');
        d.style.boxSizing = '';
      };
    });
  }

  /* ================= Apparition au défilement (leur motion-element / grid-list) =================
     Seul ce qui est SOUS l'écran au chargement est caché puis animé : rien ne clignote en haut de page,
     et la grande photo (LCP) n'est jamais masquée. */
  function initApparition() {
    if (reduit || !('IntersectionObserver' in window) || !Element.prototype.animate) return;
    var main = $('main');
    if (!main) return;
    var hauteur = window.innerHeight;
    var EXCLU = '.produit, .collante, .defile, .tb-panier-tiroir, .tb-pp, summary, details, .pc, .tuile, .tb-coll-seo-corps, form';
    function sousEcran(el) { return el.getBoundingClientRect().top > hauteur; }
    function libre(el) { return !el.closest(EXCLU); }

    var vues = new IntersectionObserver(function (entrees) {
      entrees.forEach(function (en) {
        if (!en.isIntersecting) return;
        vues.unobserve(en.target);
        var el = en.target;
        if (el._tbGrille) {
          el._tbGrille.forEach(function (c, i) {
            var a = c.animate([{ opacity: 0.01, transform: 'translateY(35px)', visibility: 'hidden' }, { opacity: 1, transform: 'none', visibility: 'visible' }],
              { duration: 500, delay: i * 100, easing: COURBE_APPARITION, fill: 'forwards' });
            a.onfinish = function () { c.classList.remove('tb-r-grille'); a.cancel(); };
          });
        } else if (el._tbZoom) {
          var z = el.animate([{ transform: 'scale(1.02)' }, { transform: 'none' }], { duration: 1000, easing: COURBE_APPARITION, fill: 'forwards' });
          z.onfinish = function () { el.style.transform = ''; z.cancel(); if (el._tbCadre) el._tbCadre.style.overflow = ''; };
        } else {
          var m = el.animate([{ opacity: 0.01, transform: 'translateY(25px)' }, { opacity: 1, transform: 'none' }],
            { duration: 500, delay: el._tbDelai || 0, easing: COURBE_APPARITION, fill: 'forwards' });
          m.onfinish = function () { el.classList.remove('tb-r-monte'); m.cancel(); };
        }
      });
    }, { rootMargin: '0px 0px -50px 0px' });

    /* 1. Titres, paragraphe qui suit un titre, boutons : montent de 25 px */
    $$('.shopify-section', main).forEach(function (sec) {
      var cibles = $$('h2, h2 + p, .btn', sec).filter(function (el) { return libre(el) && sousEcran(el); });
      cibles.forEach(function (el, i) {
        el._tbDelai = el.classList.contains('btn') ? 250 : Math.min(i, 3) * 50;
        el.classList.add('tb-r-monte');
        vues.observe(el);
      });
    });

    /* 2. Grilles de cartes produits et de tuiles : les éléments montent un par un */
    var parents = [];
    $$('.pc, .tuile', main).forEach(function (c) {
      if (c.closest('.produit, .collante, .tb-panier-tiroir')) return;
      var p = c.parentElement;
      while (p && p !== main && p.children.length === 1) p = p.parentElement;
      if (p && parents.indexOf(p) < 0) parents.push(p);
    });
    parents.forEach(function (p) {
      var enfants = Array.prototype.slice.call(p.children).filter(function (c) { return c.matches('.pc, .tuile') || c.querySelector('.pc, .tuile'); });
      if (enfants.length < 2 || !sousEcran(p)) return;
      enfants.forEach(function (c) { c.classList.add('tb-r-grille'); });
      p._tbGrille = enfants;
      vues.observe(p);
    });

    /* 3. Photos des sections (hors cartes et fiche) : passent de 102 % à 100 % en 1 s */
    /* Le cadre de la photo coupe le débordement du zoom : soit il le fait déjà (overflow), soit il a
       exactement la taille de la photo et on le coupe le temps de l'animation seulement. */
    $$('img', main).forEach(function (img) {
      if (img.closest('.produit, .pc, .tuile, .tb-panier-tiroir, .tb-pp, .collante, .heros')) return;
      var parent = img.parentElement;
      if (!parent || !sousEcran(img)) return;
      var ri = img.getBoundingClientRect(), rp = parent.getBoundingClientRect();
      var coupe = getComputedStyle(parent).overflow !== 'visible';
      var memeTaille = ri.width > 40 && Math.abs(ri.width - rp.width) < 3 && Math.abs(ri.height - rp.height) < 3;
      if (!coupe && !memeTaille) return;
      if (!coupe) { img._tbCadre = parent; parent.style.overflow = 'hidden'; }
      img.style.transform = 'scale(1.02)';
      img._tbZoom = true;
      vues.observe(img);
    });
  }

  initHeader();
  initAccordeons();
  initApparition();
  majPastille();
})();
