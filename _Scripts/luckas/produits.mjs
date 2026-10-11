// Repère le produit cité dans la question, par son nom complet ou un surnom, fautes comprises.
import { jetons } from './normaliser.mjs';
import { distance, tolerance } from './distance.mjs';

const egal = (a, b) => a === b || (!/\d/.test(b) && distance(a, b, tolerance(b.length)) <= tolerance(b.length));

export function creerDetecteur(produits) {
  const noms = [];
  for (const p of produits) {
    for (const nom of [p.nom, ...(p.surnoms ?? [])]) {
      const t = jetons(nom);
      if (t.length) noms.push({ handle: p.handle, t });
    }
  }
  return bruts => {
    let meilleur = null;
    for (const n of noms) {
      const indices = new Set();
      let complet = true;
      for (const m of n.t) {
        const i = bruts.findIndex((b, k) => !indices.has(k) && egal(b, m));
        if (i < 0) { complet = false; break; }
        indices.add(i);
      }
      if (complet && (!meilleur || indices.size > meilleur.indices.size)) meilleur = { handle: n.handle, indices };
    }
    return meilleur;
  };
}
