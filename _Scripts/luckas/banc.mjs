#!/usr/bin/env node
// Mesure le taux de bonnes réponses de Luckas sur des questions écrites à part de la base.
// Lancer : node _Scripts/luckas/banc.mjs Niches/luminaires/luckas
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { creerLuckas } from './moteur.mjs';

export function lireBanc(texte) {
  const cas = [];
  for (const ligne of texte.split(/\r?\n/)) {
    const m = ligne.trim().match(/^-\s+(.+?)\s+=>\s+(\S+)((?:\s+[#@]\S+)*)\s*$/);
    if (!m) continue;
    const suffixes = m[3].trim().split(/\s+/).filter(Boolean);
    cas.push({
      tours: m[1].split('||').map(s => s.trim()),
      attendu: m[2],
      produit: suffixes.find(s => s.startsWith('#'))?.slice(1) ?? null,
      page: suffixes.find(s => s.startsWith('@'))?.slice(1) ?? null
    });
  }
  return cas;
}

// Une réponse double (deux sujets à égalité, les deux réponses données) est bonne si l'une des deux
// est l'intention attendue : le client a son information. Elle est comptée à part dans `doubles`.
export function evaluer(base, cas) {
  const echecs = [];
  let doubles = 0;
  for (const c of cas) {
    const l = creerLuckas(base, { produitPage: c.page ? { handle: c.page } : null, alea: () => 0 });
    let r;
    for (const t of c.tours) r = l.repondre(t);
    const obtenu = ['repli', 'precision', 'modele', 'double'].includes(r.type) ? r.type : r.intention;
    const produitOk = !c.produit || r.produit === c.produit;
    const doubleOk = r.type === 'double' && r.intentions?.includes(c.attendu) && produitOk;
    if (doubleOk) doubles++;
    const bon = (obtenu === c.attendu && produitOk) || doubleOk;
    if (!bon) echecs.push({ ...c, obtenu, produitObtenu: r.produit, texte: r.texte });
  }
  return { total: cas.length, bons: cas.length - echecs.length, doubles, echecs };
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const dossier = process.argv[2];
  const config = JSON.parse(fs.readFileSync(path.join(dossier, 'config.json'), 'utf8'));
  const base = JSON.parse(fs.readFileSync(path.resolve(dossier, config.sortie), 'utf8'));
  const cas = lireBanc(fs.readFileSync(path.join(dossier, 'banc/questions.md'), 'utf8'));
  const r = evaluer(base, cas);
  for (const e of r.echecs) console.log(`✗ ${e.tours.join(' || ')}\n   attendu ${e.attendu}${e.produit ? ' #' + e.produit : ''}, obtenu ${e.obtenu}${e.produitObtenu ? ' #' + e.produitObtenu : ''} : « ${e.texte} »`);
  const taux = r.bons / r.total;
  const repliRate = r.echecs.filter(e => e.attendu === 'repli').length;
  const strict = (r.bons - r.doubles) / r.total;
  console.log(`\n${r.bons}/${r.total} bonnes réponses (${(taux * 100).toFixed(1)} %), dont ${r.doubles} réponse(s) double(s) qui contiennent la bonne ; strict : ${(strict * 100).toFixed(1)} %. ${repliRate} question(s) hors base qui ont reçu une réponse.`);
  if (taux < 0.9 || repliRate > 0) process.exit(1);
}
