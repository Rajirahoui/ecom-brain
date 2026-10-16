/* Calinuage, thème maison. Un module par comportement ; aucune dépendance. */
(function () {
  'use strict';
  var Cl = window.Calinuage = window.Calinuage || {};

  Cl.une = function (sel, racine) { return (racine || document).querySelector(sel); };
  Cl.toutes = function (sel, racine) { return Array.prototype.slice.call((racine || document).querySelectorAll(sel)); };

  /* Navigation : méga-menu, tiroir mobile, panneau de recherche, accordéons du pied. */
  Cl.nav = {
    init: function () {
      var mega = Cl.une('[data-cl="mega"]'), chevron = Cl.une('[data-cl="chevron"]'),
          tiroir = Cl.une('[data-cl="tiroir"]'), voile = Cl.une('[data-cl="voile"]'),
          burger = Cl.une('[data-cl="burger"]'), recherche = Cl.une('[data-cl="recherche"]'),
          loupe = Cl.une('[data-cl="loupe"]'), entete = Cl.une('[data-cl="entete"]');

      function megaOuvert(oui) {
        if (!mega) return;
        mega.classList.toggle('on', oui);
        if (chevron) chevron.setAttribute('aria-expanded', oui ? 'true' : 'false');
        if (oui) rechercheOuverte(false);
      }
      function rechercheOuverte(oui) {
        if (!recherche) return;
        recherche.classList.toggle('on', oui);
        if (loupe) loupe.setAttribute('aria-expanded', oui ? 'true' : 'false');
        if (oui) {
          megaOuvert(false);
          var champ = Cl.une('input[name="q"]', recherche);
          if (champ) champ.focus();
        }
      }
      function tiroirOuvert(oui) {
        if (!tiroir) return;
        tiroir.classList.toggle('on', oui);
        if (voile) voile.classList.toggle('on', oui);
        document.body.classList.toggle('cl-fige', oui);
        if (burger) burger.setAttribute('aria-expanded', oui ? 'true' : 'false');
        if (oui) {
          megaOuvert(false); rechercheOuverte(false);
          var fermer = Cl.une('[data-cl="fermer"]', tiroir);
          if (fermer) fermer.focus();
        } else if (burger) {
          burger.focus();
        }
      }

      if (chevron) chevron.addEventListener('click', function () { megaOuvert(!mega.classList.contains('on')); });
      var lienMega = Cl.une('[data-cl="lien-mega"]');
      if (lienMega && window.matchMedia('(hover: hover)').matches) {
        lienMega.addEventListener('mouseenter', function () { megaOuvert(true); });
        if (entete) entete.addEventListener('mouseleave', function () { megaOuvert(false); });
      }
      if (loupe) loupe.addEventListener('click', function () { rechercheOuverte(!recherche.classList.contains('on')); });
      if (burger) burger.addEventListener('click', function () { tiroirOuvert(true); });
      if (voile) voile.addEventListener('click', function () { tiroirOuvert(false); });
      if (tiroir) {
        var fermer = Cl.une('[data-cl="fermer"]', tiroir);
        if (fermer) fermer.addEventListener('click', function () { tiroirOuvert(false); });
        tiroir.addEventListener('keydown', function (e) {
          if (e.key !== 'Tab') return;
          var f = Cl.toutes('a[href], button:not([disabled])', tiroir).filter(function (el) { return el.offsetParent !== null; });
          if (!f.length) return;
          var premier = f[0], dernier = f[f.length - 1];
          if (e.shiftKey && document.activeElement === premier) { e.preventDefault(); dernier.focus(); }
          else if (!e.shiftKey && document.activeElement === dernier) { e.preventDefault(); premier.focus(); }
        });
      }
      Cl.toutes('[data-cl="sous"]').forEach(function (b) {
        b.addEventListener('click', function () {
          var liste = document.getElementById(b.getAttribute('aria-controls'));
          var oui = !liste.classList.contains('on');
          liste.classList.toggle('on', oui);
          b.setAttribute('aria-expanded', oui ? 'true' : 'false');
          var signe = Cl.une('[data-cl="signe"]', b);
          if (signe) signe.textContent = oui ? '−' : '+';
        });
      });
      Cl.toutes('[data-cl="pied"]').forEach(function (b) {
        b.addEventListener('click', function () {
          var corps = document.getElementById(b.getAttribute('aria-controls'));
          var oui = !corps.classList.contains('on');
          corps.classList.toggle('on', oui);
          b.setAttribute('aria-expanded', oui ? 'true' : 'false');
          var signe = Cl.une('[data-cl="signe"]', b);
          if (signe) signe.textContent = oui ? '−' : '+';
        });
      });
      document.addEventListener('keydown', function (e) {
        if (e.key !== 'Escape') return;
        if (tiroir && tiroir.classList.contains('on')) tiroirOuvert(false);
        megaOuvert(false); rechercheOuverte(false);
      });
    }
  };

  /* Feuille du bas mobile « Filtrer et trier » et fermeture du menu de tri. */
  Cl.filtres = {
    init: function () {
      var feuille = Cl.une('[data-cl="feuille"]'), voile = Cl.une('[data-cl="feuille-voile"]'),
          ouvrir = Cl.une('[data-cl="feuille-ouvrir"]');
      function ouverte(oui) {
        if (!feuille) return;
        feuille.classList.toggle('on', oui);
        if (voile) voile.classList.toggle('on', oui);
        document.body.classList.toggle('cl-fige', oui);
        if (ouvrir) {
          ouvrir.setAttribute('aria-expanded', oui ? 'true' : 'false');
          if (!oui) ouvrir.focus();
        }
        if (oui) { var f = Cl.une('[data-cl="feuille-fermer"]', feuille); if (f) f.focus(); }
      }
      if (ouvrir) ouvrir.addEventListener('click', function () { ouverte(true); });
      if (voile) voile.addEventListener('click', function () { ouverte(false); });
      Cl.toutes('[data-cl="feuille-fermer"]').forEach(function (b) { b.addEventListener('click', function () { ouverte(false); }); });
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && feuille && feuille.classList.contains('on')) ouverte(false);
      });
      document.addEventListener('click', function (e) {
        Cl.toutes('details.cl-tri[open]').forEach(function (d) { if (!d.contains(e.target)) d.removeAttribute('open'); });
      });
    }
  };

  /* Fiche : état du bouton d'ajout. Bloqué si la variante est épuisée, ou si le prénom manque (fiche brodée). */
  Cl.majBouton = function (fiche) {
    var form = document.getElementById(fiche.dataset.formulaire);
    if (!form) return;
    var dispo = form.dataset.dispo !== '0';
    var champ = Cl.une('[data-cl="prenom"]', fiche);
    var prenomOk = !champ || champ.value.trim() !== '';
    Cl.toutes('[data-cl="ajouter"]', fiche.parentNode).forEach(function (b) {
      b.disabled = !(dispo && prenomOk);
      if (!dispo) b.textContent = 'Épuisé';
      else if (champ) b.textContent = prenomOk ? (b.dataset.textePret || 'Ajouter au panier') : (b.dataset.texteVide || 'Ajouter au panier');
      else b.textContent = 'Ajouter au panier';
    });
  };

  /* Fiche : choix de variante par boutons radio, galerie, quantité. */
  Cl.variantes = {
    init: function () {
      Cl.toutes('[data-cl="fiche"]').forEach(function (fiche) {
        var form = document.getElementById(fiche.dataset.formulaire);
        var donnees = Cl.une('script[data-cl="variantes"]', fiche);
        if (!form || !donnees) return;
        var variantes = JSON.parse(donnees.textContent);
        var champId = Cl.une('[data-cl="variante-id"]', form);

        function choisies() {
          var sel = [];
          Cl.toutes('[data-cl-option]:checked', fiche).forEach(function (r) { sel[+r.dataset.clOption] = r.value; });
          return sel;
        }
        function trouver(sel) {
          return variantes.find(function (v) {
            return sel.every(function (val, i) { return val === undefined || v.options[i] === val; });
          });
        }
        function montrerMedia(id) {
          if (!id) return;
          var vue = Cl.une('[data-cl-media="' + id + '"]', fiche);
          if (!vue) return;
          Cl.toutes('.cl-vue', fiche).forEach(function (x) { x.classList.toggle('on', x === vue); });
          Cl.toutes('[data-cl-vignette]', fiche).forEach(function (b) {
            var on = b.dataset.clVignette === String(id);
            b.setAttribute('aria-pressed', on ? 'true' : 'false');
            b.style.borderColor = on ? '#3D6A8E' : 'transparent';
          });
        }
        function appliquer() {
          var sel = choisies();
          var v = trouver(sel);
          if (!v) { form.dataset.dispo = '0'; Cl.majBouton(fiche); return; }
          champId.value = v.id;
          form.dataset.dispo = v.dispo ? '1' : '0';
          Cl.toutes('[data-cl="prix"]').forEach(function (e) { e.textContent = v.prix; });
          Cl.toutes('[data-cl-option-libelle]', fiche).forEach(function (e) {
            var g = e.closest('[data-cl-option-groupe]');
            e.textContent = sel[+g.dataset.clOptionGroupe] || '';
          });
          Cl.toutes('[data-cl-prix-formule]', fiche).forEach(function (e) {
            var groupe = e.closest('[data-cl-option-groupe]');
            var i = +groupe.dataset.clOptionGroupe;
            var essai = sel.slice(); essai[i] = e.dataset.clPrixFormule;
            var w = trouver(essai);
            if (w) e.textContent = w.prix;
          });
          montrerMedia(v.media);
          var url = new URL(window.location.href);
          url.searchParams.set('variant', v.id);
          window.history.replaceState({}, '', url.toString());
          Cl.majBouton(fiche);
          fiche.dispatchEvent(new CustomEvent('cl:variante', { detail: v }));
        }

        Cl.toutes('[data-cl-option]', fiche).forEach(function (r) { r.addEventListener('change', appliquer); });
        Cl.toutes('[data-cl-vignette]', fiche).forEach(function (b) {
          b.addEventListener('click', function () { montrerMedia(b.dataset.clVignette); });
        });
        var qte = Cl.une('[data-cl="quantite"]', form);
        var moins = Cl.une('[data-cl="moins"]', form), plus = Cl.une('[data-cl="plus"]', form);
        if (qte && moins) moins.addEventListener('click', function () { qte.value = Math.max(1, (+qte.value || 1) - 1); });
        if (qte && plus) plus.addEventListener('click', function () { qte.value = Math.min(20, (+qte.value || 1) + 1); });
        var double = Cl.une('[data-cl="choisir-double"]');
        if (double) double.addEventListener('click', function () {
          var r = Cl.toutes('[data-cl-option]', fiche).find(function (x) { return /double/i.test(x.value); });
          if (r) { r.checked = true; appliquer(); r.closest('fieldset').scrollIntoView({ behavior: 'smooth', block: 'center' }); }
        });
        form.dataset.dispo = (trouver(choisies()) || { dispo: true }).dispo ? '1' : '0';
        Cl.majBouton(fiche);
      });
    }
  };

  /* Fiche brodée : prénom nettoyé (lettres, espace, trait d'union, apostrophe), aperçu en direct. */
  Cl.perso = {
    nettoyer: function (texte, max) {
      return texte.replace(/[^\p{L}\p{M} '’-]/gu, '').replace(/\s{2,}/g, ' ').slice(0, max);
    },
    init: function () {
      Cl.toutes('[data-cl-perso]').forEach(function (fiche) {
        var champ = Cl.une('[data-cl="prenom"]', fiche);
        var texte = Cl.une('[data-cl="apercu-texte"]', fiche);
        var svg = Cl.une('[data-cl="apercu-svg"] svg', fiche);
        var vide = texte ? texte.textContent : '';
        var max = champ ? (+champ.getAttribute('maxlength') || 12) : 12;
        var teinte = null;
        if (champ) champ.addEventListener('input', function () {
          var propre = Cl.perso.nettoyer(champ.value, max);
          if (propre !== champ.value) champ.value = propre;
          if (texte) texte.textContent = propre.trim() || vide;
          Cl.majBouton(fiche);
        });
        Cl.toutes('[data-cl-police]', fiche).forEach(function (r) {
          r.addEventListener('change', function () {
            if (!texte) return;
            texte.style.fontFamily = r.dataset.clPolice;
            texte.style.textTransform = r.dataset.clCasse;
          });
        });
        Cl.toutes('[data-cl-fil]', fiche).forEach(function (r) {
          r.addEventListener('change', function () {
            if (texte) texte.setAttribute('fill', r.dataset.clFil);
            var lib = Cl.une('[data-cl="fil-libelle"]', fiche);
            if (lib) lib.textContent = r.value;
          });
        });
        if (svg) {
          var corps = Cl.une('path', svg);
          teinte = corps ? corps.getAttribute('fill') : null;
        }
        fiche.addEventListener('cl:variante', function () {
          var coche = Cl.une('.cl-pastille input[data-cl-option]:checked', fiche);
          if (!coche || !svg || !teinte) return;
          var nouvelle = getComputedStyle(coche.parentNode).getPropertyValue('--teinte').trim();
          if (!nouvelle) return;
          Cl.toutes('[fill]', svg).forEach(function (e) {
            if (e.getAttribute('fill').toLowerCase() === teinte.toLowerCase()) e.setAttribute('fill', nouvelle);
          });
          teinte = nouvelle;
        });
      });
    }
  };

  document.addEventListener('DOMContentLoaded', function () {
    Object.keys(Cl).forEach(function (nom) {
      if (Cl[nom] && typeof Cl[nom].init === 'function') Cl[nom].init();
    });
  });
})();
