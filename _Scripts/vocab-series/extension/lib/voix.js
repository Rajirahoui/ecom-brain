// Voix britannique du Mac pour le bouton 🔊 : Crunchyroll n'a pas de doublage anglais britannique.
// Script classique, testé par node:test.
(function (racine) {
  'use strict';

  function estBritannique(v) {
    return /^en[-_]GB$/i.test((v && v.lang) || '');
  }

  // Daniel (voix naturelle de macOS) d'abord, puis les voix Google UK de Chrome, puis n'importe quelle voix en-GB.
  function choisirVoixBritannique(voix) {
    const gb = (voix || []).filter(estBritannique);
    return gb.find((v) => /^Daniel\b/.test(v.name)) || gb.find((v) => /^Google UK English/.test(v.name)) || gb[0] || null;
  }

  // Les noms entre crochets ([ZOROME]), les bruitages ([gasps]) et la musique (♪) ne se lisent pas.
  function texteAPrononcer(texte) {
    return String(texte).replace(/\[[^\]]*\]/g, ' ').replace(/[♪♫]/g, ' ').replace(/\s+/g, ' ').trim();
  }

  const api = { choisirVoixBritannique, texteAPrononcer };
  racine.VocabVoix = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof globalThis !== 'undefined' ? globalThis : this);
