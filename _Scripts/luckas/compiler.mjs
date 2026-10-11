#!/usr/bin/env node
// Compile la base de Luckas : Markdown + produits → JSON lu par le navigateur.
// Lancer : node _Scripts/luckas/compiler.mjs Niches/luminaires/luckas [--sans-grammaire]
import fs from 'node:fs';
import path from 'node:path';
import { assembler, textesAVerifier } from './assembler.mjs';
import { motsDe, fautesMacOS, fautesLanguageTool } from './orthographe.mjs';

const dossier = process.argv[2];
const sansGrammaire = process.argv.includes('--sans-grammaire');
if (!dossier) { console.error('Usage : node _Scripts/luckas/compiler.mjs <dossier> [--sans-grammaire]'); process.exit(2); }

const config = JSON.parse(fs.readFileSync(path.join(dossier, 'config.json'), 'utf8'));
const produits = JSON.parse(fs.readFileSync(path.join(dossier, 'produits.json'), 'utf8'));
const dossierBase = path.join(dossier, 'base');
const fichiers = fs.readdirSync(dossierBase).filter(f => f.endsWith('.md')).sort()
  .map(nom => ({ nom, texte: fs.readFileSync(path.join(dossierBase, nom), 'utf8') }));

// produits-live.json (extraire_produits.py) : la liste des produits en ligne, pour n'en oublier aucun.
const cheminLive = path.join(dossier, 'produits-live.json');
const handlesEnLigne = fs.existsSync(cheminLive) ? JSON.parse(fs.readFileSync(cheminLive, 'utf8')).map(p => p.handle) : [];
const { base, erreurs, stats } = assembler({ fichiers, produits, config, handlesEnLigne });

const textes = textesAVerifier(base);
const blanche = [...config.listeBlanche, ...produits.flatMap(p => motsDe(`${p.nom} ${(p.surnoms ?? []).join(' ')}`))];
const fautes = await fautesMacOS(textes.flatMap(motsDe), blanche);
for (const f of fautes) erreurs.push(`orthographe : « ${f} » (dans « ${textes.find(t => motsDe(t).includes(f))} »)`);

if (!sansGrammaire) {
  try {
    for (const g of await fautesLanguageTool(textes, { ignorer: config.reglesIgnorees ?? [] })) {
      if (blanche.some(b => b.toLowerCase() === g.extrait.toLowerCase())) continue;
      erreurs.push(`grammaire : ${g.message} « ${g.extrait} » dans « ${g.texte} »`);
    }
  } catch (e) {
    erreurs.push(`grammaire non vérifiée (${e.message}) : relancer, ou --sans-grammaire pour un essai local`);
  }
}

console.log(`${stats.intentions} intentions, ${stats.formulations} formulations, ${stats.reponses} réponses, ${stats.produits} produits.`);
if (erreurs.length) {
  for (const e of erreurs) console.error(`✗ ${e}`);
  console.error(`\n${erreurs.length} erreur(s) : rien n’est écrit.`);
  process.exit(1);
}
const sortie = path.resolve(dossier, config.sortie);
fs.writeFileSync(sortie, JSON.stringify({ version: new Date().toISOString(), ...base }));
console.log(`Écrit : ${sortie} (${(fs.statSync(sortie).size / 1024).toFixed(0)} Ko)`);
