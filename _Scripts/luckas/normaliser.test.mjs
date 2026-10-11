import test from 'node:test';
import assert from 'node:assert/strict';
import { jetons, racine, sansAccents } from './normaliser.mjs';

test('retire accents, majuscules, ponctuation et mots vides', () => {
  assert.deepEqual(jetons('Quel est le DÉLAI de livraison ?'), ['delai', 'livraison']);
});

test('déplie le langage SMS', () => {
  assert.deepEqual(jetons('c koi le delai de livraison stp'), ['delai', 'livraison']);
  assert.deepEqual(jetons('ya un pb avec ma cmd'), ['probleme', 'commande']);
});

test('garde les nombres et les culots', () => {
  assert.deepEqual(jetons('ampoule E27 de 60 W'), ['ampoule', 'e27', '60']);
});

test('gère les apostrophes droites et typographiques', () => {
  assert.deepEqual(jetons('L’ampoule n’est pas fournie'), ['ampoule', 'pas', 'fournie']);
  assert.deepEqual(jetons("L'ampoule n'est pas fournie"), ['ampoule', 'pas', 'fournie']);
});

test('œ et texte vide', () => {
  assert.deepEqual(jetons('Œuvre'), ['oeuvre']);
  assert.deepEqual(jetons('  ?! '), []);
});

test('racine regroupe singulier, pluriel, féminin et dérivés', () => {
  assert.equal(racine('ampoules'), racine('ampoule'));
  assert.equal(racine('incluse'), racine('inclus'));
  assert.equal(racine('commandes'), racine('commander'));
  assert.equal(racine('remboursement'), racine('rembourse'));
  assert.equal(racine('couleurs'), racine('couleur'));
  assert.equal(racine('hauteur'), racine('haute'));
});

test('racine ne touche ni aux mots courts ni aux nombres', () => {
  assert.equal(racine('cm'), 'cm');
  assert.equal(racine('e27'), 'e27');
  assert.equal(racine('2700'), '2700');
});

test('sansAccents', () => assert.equal(sansAccents('électricité'), 'electricite'));

test('les mots de liaison, auxiliaires et verbes de politesse sont vides', () => {
  assert.deepEqual(jetons('Est-ce qu’il faudra aussi que je fasse ça moi-même, c’est possible ?'), []);
  assert.deepEqual(jetons('Au bout de combien de jours j’aurai le colis chez moi ?'), ['combien', 'jours', 'colis']);
});

test('« cest » se déplie comme « c’est »', () => assert.deepEqual(jetons('cest quoi le prix'), ['prix']));
