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

  document.addEventListener('DOMContentLoaded', function () {
    Object.keys(Cl).forEach(function (nom) {
      if (Cl[nom] && typeof Cl[nom].init === 'function') Cl[nom].init();
    });
  });
})();
