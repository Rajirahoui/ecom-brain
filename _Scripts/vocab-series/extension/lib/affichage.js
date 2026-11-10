// Aides d'affichage du panneau : normaliser un mot, surligner les expressions d'une ligne,
// choisir les lignes à montrer à l'instant t. Script classique, testé par node:test.
(function (racine) {
  'use strict';

  function cleMot(mot) {
    return String(mot).replace(/[‘’]/g, "'").replace(/\s+/g, ' ').trim().toLowerCase();
  }

  // Même longueur que le texte d'origine, pour que les positions trouvées restent valables.
  function normaliser(texte) {
    return texte
      .split('')
      .map((c) => {
        if (c === '‘' || c === '’') return "'";
        const l = c.toLowerCase();
        return l.length === 1 ? l : c;
      })
      .join('');
  }

  const LETTRE = /[\p{L}\p{N}]/u;

  function segments(texte, expressions) {
    if (!texte) return [];
    const norm = normaliser(texte);
    const pris = new Array(texte.length).fill(false);
    const trouves = [];
    const tri = [...new Set(expressions.map(cleMot).filter(Boolean))].sort((a, b) => b.length - a.length);
    for (const expr of tri) {
      let depuis = 0;
      for (;;) {
        const i = norm.indexOf(expr, depuis);
        if (i === -1) break;
        const fin = i + expr.length;
        depuis = i + 1;
        if (i > 0 && LETTRE.test(norm[i - 1])) continue;
        if (fin < norm.length && LETTRE.test(norm[fin])) continue;
        if (pris.slice(i, fin).some(Boolean)) continue;
        pris.fill(true, i, fin);
        trouves.push([i, fin]);
      }
    }
    trouves.sort((a, b) => a[0] - b[0]);
    const morceaux = [];
    let curseur = 0;
    for (const [i, fin] of trouves) {
      if (i > curseur) morceaux.push({ texte: texte.slice(curseur, i), mot: false });
      morceaux.push({ texte: texte.slice(i, fin), mot: true });
      curseur = fin;
    }
    if (curseur < texte.length) morceaux.push({ texte: texte.slice(curseur), mot: false });
    return morceaux;
  }

  function lignesAMontrer(lignes, t, max = 30) {
    const courantes = [];
    let derniere = -1;
    lignes.forEach((l, i) => {
      if (l.debut <= t && t < l.fin) courantes.push(i);
      if (l.debut <= t) derniere = i;
    });
    // Entre deux lignes, la dernière reste affichée le temps de la lire.
    if (!courantes.length && derniere >= 0) courantes.push(derniere);
    // Toutes les lignes déjà dites, y compris une réplique courte lancée pendant une plus longue.
    const avant = [];
    for (let i = derniere; i >= 0 && avant.length < max; i--) {
      if (!courantes.includes(i)) avant.push(i);
    }
    return { courantes, avant };
  }

  // Raji veut le sens des mots séparés dans tous les cas, même sur les lignes courtes : on ne saute que
  // les articles et les pronoms personnels.
  const MOTS_DE_BASE = new Set('a an the i you he she it we they me him her us them'.split(' '));

  // Les mots d'une ligne à traduire un par un, dans l'ordre, sans doublon. Les noms de personnage entre
  // crochets des sous-titres CC ([ZOROME]) sont ignorés ; les bruitages ([gasps]) sont gardés.
  function motsATraduire(texte, connus) {
    const crochets = [...texte.matchAll(/\[[^\]]*\]/g)].map((m) => [m.index, m.index + m[0].length]);
    const vus = new Set();
    const mots = [];
    for (const m of texte.matchAll(/[A-Za-z]+(?:['’][A-Za-z]+)*/g)) {
      const mot = m[0];
      const dansCrochets = crochets.some(([a, b]) => m.index >= a && m.index < b);
      if (dansCrochets && mot === mot.toUpperCase()) continue;
      const cle = cleMot(mot);
      if (vus.has(cle) || MOTS_DE_BASE.has(cle) || connus.has(cle)) continue;
      vus.add(cle);
      mots.push(mot);
    }
    return mots;
  }

  // Claude d'abord ; à défaut, la traduction instantanée de Chrome, marquée comme telle.
  function choisirContenu(claude, rapide) {
    if (claude) return { ...claude, rapide: false };
    if (rapide) return { ...rapide, rapide: true };
    return null;
  }

  const api = { cleMot, segments, lignesAMontrer, motsATraduire, choisirContenu };
  racine.VocabAffichage = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof globalThis !== 'undefined' ? globalThis : this);
