// Ramène chaque mot du visiteur à une forme commune : sa famille (« livrer » → livraison),
// sinon le mot connu le plus proche s'il a fait une faute, sinon sa racine.
import { racine, sansAccents } from './normaliser.mjs';
import { distance, tolerance } from './distance.mjs';

export function creerVocabulaire({ familles = [], mots = [] }) {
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
  const liste = [...connus];

  const famille = m => exacts.get(m) ?? prefixes.find(([p]) => m.startsWith(p))?.[1] ?? null;

  function corriger(m) {
    const tol = tolerance(m.length);
    if (!tol || /\d/.test(m)) return null;
    let meilleur = null;
    let dMin = tol + 1;
    for (const w of liste) {
      if (Math.abs(w.length - m.length) > tol) continue;
      const d = distance(m, w, tol);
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
        r = c ? (famille(c) ?? racine(c)) : racine(m);
      }
    }
    cache.set(m, r);
    return r;
  }

  return { canon, famille, corriger };
}
