import test from 'node:test';
import assert from 'node:assert/strict';
import { creerVocabulaire } from './vocabulaire.mjs';
import { racine } from './normaliser.mjs';

const voc = creerVocabulaire({
  familles: [{ canon: 'livraison', motifs: ['livr*', 'expédi*', 'envoi'] }],
  mots: ['ampoule', 'livraison', 'dimensions', 'commande']
});

test('famille par préfixe et par mot exact', () => {
  assert.equal(voc.canon('livrer'), 'livraison');
  assert.equal(voc.canon('expedie'), 'livraison');
  assert.equal(voc.canon('envoi'), 'livraison');
});
test('mot connu : sa racine', () => assert.equal(voc.canon('ampoule'), racine('ampoule')));
test('faute corrigée vers le mot connu', () => {
  assert.equal(voc.canon('ampoul'), racine('ampoule'));
  assert.equal(voc.canon('dimentions'), racine('dimensions'));
});
test('faute corrigée puis rangée dans sa famille', () => assert.equal(voc.canon('lviraison'), 'livraison'));
test('mot inconnu sans voisin : sa racine', () => assert.equal(voc.canon('zebres'), racine('zebres')));
test('un nombre n’est jamais corrigé', () => assert.equal(voc.canon('28'), '28'));

test('fautes de frappe d’un vrai client : mots courts et doubles fautes, même première lettre', () => {
  const v = creerVocabulaire({ familles: [], mots: ['bien', 'produit', 'ampoule', 'siege', 'tenir'] });
  assert.equal(v.canon('bine'), racine('bien'));
  assert.equal(v.canon('prouydit'), racine('produit'));
  assert.equal(v.canon('empoule'), racine('ampoule'));
  assert.notEqual(v.canon('liege'), racine('siege'));
  assert.notEqual(v.canon('venir'), racine('tenir'));
});

test('un mot vide mal écrit (« vodrais », « souhate ») est reconnu comme vide : canon null', () => {
  const v = creerVocabulaire({ familles: [], mots: ['produit', 'commande'], vides: new Set(['voudrais', 'souhaite', 'comment']) });
  assert.equal(v.canon('vodrais'), null);
  assert.equal(v.canon('souhate'), null);
  assert.equal(v.canon('commet'), null);
  assert.equal(v.canon('comande'), racine('commande'));
});

test('jamais de correction vers un mot de 3 lettres (« fera » ne devient pas « fer »)', () => {
  const v = creerVocabulaire({ familles: [], mots: ['fer', 'verre'] });
  assert.equal(v.corriger('fera'), null);
});
