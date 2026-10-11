// Ramène chaque mot du visiteur à une forme commune : sa famille (« livrer » → livraison),
// sinon le mot connu le plus proche s'il a fait une faute, sinon sa racine.
import { racine, sansAccents } from './normaliser.mjs';
import { distance } from './distance.mjs';

export function creerVocabulaire({ familles = [], mots = [], vides = new Set() }) {
  const prefixes = [];
  const exacts = new Map();
  for (const f of familles) {
    for (const brut of f.motifs) {
      const m = sansAccents(brut.toLowerCase().trim());
      if (m.endsWith('*')) prefixes.push([m.slice(0, -1), f.canon]);
      else exacts.set(m, f.canon);
    }
  }
  prefixes.sort((x, y) => y[0].length - x[0].length);
  const connus = new Set([...mots, ...exacts.keys()]);
  // Les mots vides servent aussi de cibles : « vodrais » est « voudrais », un mot vide, pas un mot inconnu.
  const liste = [...connus, ...[...vides].filter(v => !connus.has(v))];

  const famille = m => exacts.get(m) ?? prefixes.find(([p]) => m.startsWith(p))?.[1] ?? null;

  // Correction d'une faute de frappe. Les clients tapent vite (« bine », « prouydit », « empoule ») :
  // - 4 à 5 lettres : 1 faute, à condition de garder la première lettre (« bine » → « bien », jamais « liege » → « siege ») ;
  // - 6 à 7 lettres : 1 faute ;
  // - 8 lettres et plus : 2 fautes, la seconde seulement si la première lettre est la même.
  function corriger(m) {
    if (m.length < 4 || /\d/.test(m)) return null;
    const tol = m.length >= 8 ? 2 : 1;
    let meilleur = null;
    let dMin = tol + 1;
    for (const w of liste) {
      if (w.length < 4 || Math.abs(w.length - m.length) > tol) continue;
      const d = distance(m, w, tol);
      const memeInitiale = w[0] === m[0];
      if ((m.length < 6 || d === 2) && !memeInitiale) continue;
      if (d < dMin) { dMin = d; meilleur = w; }
    }
    return meilleur;
  }

  const cache = new Map();
  function canon(m) {
    if (cache.has(m)) return cache.get(m);
    let r = famille(m);
    if (!r) {
      if (connus.has(m)) r = racine(m);
      else {
        const c = corriger(m);
        r = c && vides.has(c) && !connus.has(c) ? null : c ? (famille(c) ?? racine(c)) : racine(m);
      }
    }
    cache.set(m, r);
    return r;
  }

  return { canon, famille, corriger };
}
