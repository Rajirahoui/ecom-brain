// Tests sur la vraie base compilée d'Estrora (theme/assets/luckas-base.json) : ce que Luckas dit vraiment.
// Lancer : node --test Niches/luminaires/luckas/luckas.test.mjs (après node _Scripts/luckas/compiler.mjs Niches/luminaires/luckas)
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { creerLuckas } from '../../../_Scripts/luckas/moteur.mjs';

const base = JSON.parse(fs.readFileSync(new URL('../theme/assets/luckas-base.json', import.meta.url), 'utf8'));
const sur = handle => creerLuckas(base, { produitPage: { handle }, alea: () => 0 });
const ATELIER = 'atelier-27-abat-jour-metal';

test('« es-tu humain ? » sous toutes ses formes : jamais « Bien sûr », toujours l’assistant virtuel', () => {
  const questions = [
    'Tu es une vraie personne ?', 'Tu es une vraie personne ou une IA ?', 'c’est une vraie personne qui me répond ?',
    'vous êtes une vraie personne', 't’es un vrai humain ?', 'je parle à un vrai conseiller ?',
    'je parle à une vraie personne ou pas ?', 'Est-ce un humain qui me répond ?', 'vous êtes un robot ?'
  ];
  for (const q of questions) {
    const r = sur(ATELIER).repondre(q);
    assert.ok(!['humain', 'question', 'ok', 'ca-va'].includes(r.intention), `${q} → ${r.intention}`);
    if (r.type === 'reponse') assert.match(r.texte, /assistant virtuel/, `${q} → ${r.texte}`);
  }
});

test('toute réponse de l’intention humain dit d’abord qui parle', () => {
  const humain = base.intentions.find(i => i.id === 'humain');
  for (const t of humain.reponses) assert.match(t, /^Je suis l’assistant virtuel d’Estrora/, t);
});

test('prix d’un autre produit : renvoie à sa fiche, jamais au bouton de la page en cours', () => {
  const r = sur(ATELIER).repondre('c’est combien la macaron ?');
  assert.equal(r.intention, 'produit-prix');
  assert.doesNotMatch(r.texte, /bouton/);
  assert.match(r.texte, /fiche de la suspension Macaron/);
});

test('le téléphone est au format international', () => {
  const tout = JSON.stringify(base);
  assert.doesNotMatch(tout, /0467 07 95 75/);
  assert.match(tout, /\+32 ?\s?467 07 95 75/);
});

test('le conseil sur les culots ne prétend pas que chaque fiche l’indique', () => {
  const culot = base.intentions.find(i => i.id === 'conseil-culot');
  for (const t of culot.reponses) assert.doesNotMatch(t, /chaque luminaire/, t);
});
