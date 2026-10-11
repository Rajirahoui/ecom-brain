import test from 'node:test';
import assert from 'node:assert/strict';
import { lireBase } from './base.mjs';

const MD = `---
tags: [luckas]
---
# Livraison
@type general

## livraison-delai
@sujet du délai de livraison
- Quel est le délai de livraison ?
- je reçois quand
> Comptez 2 à 9 jours ouvrés.
> Entre 2 et 9 jours ouvrés.

%% note pour Raji %%

## _repli
> Je n’ai pas la réponse.

## _produit-seul
> Que voulez-vous savoir sur {designation} ?

## @familles
- livraison: livr*, expédi*, envoi
`;

test('lit intentions, textes et familles', () => {
  const b = lireBase(MD, 'x.md');
  assert.equal(b.intentions.length, 1);
  const i = b.intentions[0];
  assert.equal(i.id, 'livraison-delai');
  assert.equal(i.type, 'general');
  assert.equal(i.sujet, 'du délai de livraison');
  assert.equal(i.champ, null);
  assert.deepEqual(i.formulations, ['Quel est le délai de livraison ?', 'je reçois quand']);
  assert.deepEqual(i.reponses, ['Comptez 2 à 9 jours ouvrés.', 'Entre 2 et 9 jours ouvrés.']);
  assert.equal(i.source, 'x.md:7');
  assert.deepEqual(b.textes.repli, ['Je n’ai pas la réponse.']);
  assert.deepEqual(b.textes.produitSeul, ['Que voulez-vous savoir sur {designation} ?']);
  assert.deepEqual(b.familles, [{ canon: 'livraison', motifs: ['livr*', 'expédi*', 'envoi'] }]);
});

test('intention produit : @type, @champ et >?', () => {
  const b = lireBase('## produit-dimensions\n@type produit\n@champ dimensions\n- taille\n> {dimensions}\n>? Non communiqué.', 'p.md');
  const i = b.intentions[0];
  assert.equal(i.type, 'produit');
  assert.equal(i.champ, 'dimensions');
  assert.deepEqual(i.sinon, ['Non communiqué.']);
});

test('ligne inconnue : erreur avec fichier et ligne', () => {
  assert.throws(() => lireBase('## a\nblabla', 'f.md'), /f\.md:2/);
});
