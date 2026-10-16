/* Calinuage, thème maison. Un module par comportement ; aucune dépendance. */
(function () {
  'use strict';
  var Cl = window.Calinuage = window.Calinuage || {};

  Cl.une = function (sel, racine) { return (racine || document).querySelector(sel); };
  Cl.toutes = function (sel, racine) { return Array.prototype.slice.call((racine || document).querySelectorAll(sel)); };

  document.addEventListener('DOMContentLoaded', function () {
    Object.keys(Cl).forEach(function (nom) {
      if (Cl[nom] && typeof Cl[nom].init === 'function') Cl[nom].init();
    });
  });
})();
