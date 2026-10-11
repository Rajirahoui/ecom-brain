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
  assert.match(r.texte, /fiche de la suspension géométrique colorée/);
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

test('retours : la question de Raji reçoit une réponse claire et rassurante', () => {
  const r = sur(ATELIER).repondre('et le retour sont til disponible ?');
  assert.equal(r.intention, 'retour-delai');
  assert.match(r.texte, /^(Bien sûr|Oui)/);
  assert.match(r.texte, /14 jours/);
  assert.match(r.texte, /gratuit/);
});

test('livraison : réponse simple, « 2 à 9 jours ouvrés », livraison offerte', () => {
  for (const q of ['la livraison prend combien de temps', 'délai de livraison ?', 'je la reçois quand ?']) {
    const r = sur('galet-applique-murale-verre-aluminium').repondre(q);
    assert.match(r.texte, /2 à 9 jours ouvrés/, q);
  }
});

test('garantie : « garantis 2 ans » sans détour', () => {
  const r = sur(ATELIER).repondre('il y a une garantie ?');
  assert.equal(r.intention, 'garantie-legale');
  assert.match(r.texte, /2 ans/);
  assert.match(r.texte, /^(Oui|Bien sûr)/);
});

test('aucune réponse ne commence par « Je n’ai pas »', () => {
  const tout = [...base.textes.repli, ...base.intentions.flatMap(i => [...i.reponses, ...i.sinon])];
  for (const t of tout) assert.doesNotMatch(t, /^Je n’ai pas/, t);
});

test('Luckas ne dit jamais un nom interne absent du titre que le client lit sur la fiche', () => {
  const live = JSON.parse(fs.readFileSync(new URL('./produits-live.json', import.meta.url), 'utf8'));
  const INTERNES = { 'galet-applique-murale-verre-aluminium': 'Galet', 'atelier-27-abat-jour-metal': 'Atelier 27',
    'colonne-183-lampadaire-led-variation': 'Colonne 183', 'epingle-55-applique-murale-double-tube-55-cm': 'Épingle 55',
    'macaron-suspension-deux-coques': 'Macaron' };
  const tout = JSON.stringify({ intentions: base.intentions, textes: base.textes, produits: base.produits.map(p => ({ designation: p.designation, champs: p.champs })) });
  for (const [handle, nom] of Object.entries(INTERNES)) {
    const titre = live.find(p => p.handle === handle).title;
    assert.ok(!titre.includes(nom), `${nom} est dans le titre : ce test ne s’applique plus`);
    assert.ok(!tout.includes(nom), `« ${nom} » apparaît dans ce que dit Luckas, alors que la fiche s’appelle « ${titre} »`);
  }
});
