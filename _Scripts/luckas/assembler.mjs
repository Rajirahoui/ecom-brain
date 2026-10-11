// Assemble les fichiers de la base en un seul objet, applique la typographie et refuse tout défaut.
import { lireBase } from './base.mjs';
import { typographier } from './typographie.mjs';
import { motifsInterdits } from './lint.mjs';
import { remplir } from './gabarit.mjs';

const REQUIS = ['repli', 'precision', 'modele', 'produitSeul', 'bonjour', 'accueil'];

const typoChamps = champs => Object.fromEntries(Object.entries(champs ?? {}).map(([k, v]) =>
  [k, v == null ? null : Array.isArray(v) ? v.map(typographier) : typographier(v)]));

function valeursPossibles(p) {
  const base = { nom: p.nom, designation: p.designation };
  const listes = Object.entries(p.champs).filter(([, v]) => v != null).map(([k, v]) => [k, Array.isArray(v) ? v : [v]]);
  const n = Math.max(1, ...listes.map(([, v]) => v.length));
  return Array.from({ length: n }, (_, i) => ({ ...base, pieceClient: 'salon', ...Object.fromEntries(listes.map(([k, v]) => [k, v[i % v.length]])) }));
}

export function assembler({ fichiers, produits, config, handlesEnLigne = [] }) {
  const erreurs = [];
  const base = { mail: config.mail, contact: config.contact ?? null, seuils: config.seuils, preambules: config.preambules ?? [], sujetsParDefaut: config.sujetsParDefaut ?? {}, pieces: config.pieces ?? {}, familles: [], textes: {}, intentions: [], produits: [] };
  const vus = new Map();

  for (const f of fichiers) {
    let lu;
    try { lu = lireBase(f.texte, f.nom); } catch (e) { erreurs.push(e.message); continue; }
    base.familles.push(...lu.familles);
    for (const [k, v] of Object.entries(lu.textes)) (base.textes[k] ??= []).push(...v.map(typographier));
    for (const i of lu.intentions) {
      if (vus.has(i.id)) erreurs.push(`${i.source} : identifiant en double « ${i.id} » (déjà en ${vus.get(i.id)})`);
      vus.set(i.id, i.source);
      base.intentions.push({ ...i, reponses: i.reponses.map(typographier), sinon: i.sinon.map(typographier), sujet: i.sujet && typographier(i.sujet) });
    }
  }

  base.produits = produits.map(p => ({ ...p, designation: typographier(p.designation), champs: typoChamps(p.champs) }));
  const connus = new Set(produits.map(p => p.handle));
  for (const h of handlesEnLigne) if (!connus.has(h)) erreurs.push(`produit en ligne absent de produits.json : ${h}`);

  for (const k of REQUIS) if (!base.textes[k]?.length) erreurs.push(`texte spécial manquant : _${k === 'produitSeul' ? 'produit-seul' : k}`);
  for (const t of base.textes.repli ?? []) {
    const lienContact = config.contact && t.includes(`](${config.contact})`);
    if (!t.includes(config.mail) && !lienContact) erreurs.push(`_repli : ni le mail ${config.mail} ni le lien vers la page contact dans « ${t} »`);
  }
  // Liens « [texte](/chemin) » : seulement vers une page du site, jamais vers une adresse extérieure.
  const toutTexte = [...Object.values(base.textes).flat(), ...base.intentions.flatMap(i => [...i.reponses, ...i.sinon])];
  for (const t of toutTexte) for (const m of t.matchAll(/\[[^\]]*\]\(([^)]*)\)/g)) {
    if (!/^\/[a-z0-9/_-]*$/i.test(m[1])) erreurs.push(`lien interdit (seulement une page du site, « /… ») : « ${m[0]} »`);
  }

  for (const i of base.intentions) {
    if (i.formulations.length < 3) erreurs.push(`${i.source} : « ${i.id} » a ${i.formulations.length} formulations (minimum 3)`);
    if (!i.reponses.length) erreurs.push(`${i.source} : « ${i.id} » n’a aucune réponse`);
    if (i.type === 'produit' && i.champ && !i.sinon.length) erreurs.push(`${i.source} : « ${i.id} » a un @champ mais aucune réponse >?`);
    for (const t of [...i.reponses, ...i.sinon]) {
      for (const r of motifsInterdits(t)) erreurs.push(`${i.source} : « ${i.id} » contient un motif interdit (${r}) : « ${t} »`);
    }
    if (i.type !== 'produit') {
      for (const t of i.reponses) { try { remplir(t, {}); } catch (e) { erreurs.push(`${i.source} : « ${i.id} » ${e.message}`); } }
      continue;
    }
    for (const p of base.produits) {
      for (const v of valeursPossibles(p)) {
        const manque = i.champ && v[i.champ] == null;
        for (const t of manque ? i.sinon : i.reponses) {
          try { remplir(t, v); } catch (e) { erreurs.push(`${i.source} : « ${i.id} » pour ${p.nom} : ${e.message}`); }
        }
      }
    }
  }
  for (const [k, liste] of Object.entries(base.textes)) {
    for (const t of liste) for (const r of motifsInterdits(t)) erreurs.push(`_${k} contient un motif interdit (${r}) : « ${t} »`);
  }
  for (const p of base.produits) {
    for (const [k, v] of Object.entries(p.champs)) {
      for (const t of [v].flat().filter(Boolean)) for (const r of motifsInterdits(t)) erreurs.push(`produit ${p.nom}, champ ${k} : motif interdit (${r})`);
    }
  }

  const stats = {
    intentions: base.intentions.length,
    formulations: base.intentions.reduce((n, i) => n + i.formulations.length, 0),
    reponses: base.intentions.reduce((n, i) => n + i.reponses.length + i.sinon.length, 0),
    produits: base.produits.length
  };
  base.intentions = base.intentions.map(({ source, ...i }) => i);
  return { base, erreurs, stats };
}

const EXEMPLES = { designation: 'la lampe Atelier', nom: 'Atelier', sujetA: 'du délai de livraison', sujetB: 'des frais de livraison' };

// Un lien « [texte](/page) » se vérifie comme son seul texte.
const sansLiens = t => t.replace(/\[([^\]]+)\]\([^)]*\)/g, '$1');

export function textesAVerifier(base) {
  const out = new Set(Object.values(base.textes).flat().map(t => sansLiens(remplir(t, EXEMPLES))));
  for (const i of base.intentions) {
    if (i.type !== 'produit') { i.reponses.forEach(t => out.add(sansLiens(t))); continue; }
    for (const p of base.produits) {
      for (const v of valeursPossibles(p)) {
        const manque = i.champ && v[i.champ] == null;
        for (const t of manque ? i.sinon : i.reponses) { try { out.add(sansLiens(remplir(t, v))); } catch { /* signalé par assembler */ } }
      }
    }
  }
  return [...out];
}
