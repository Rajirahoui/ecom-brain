import test from 'node:test';
import assert from 'node:assert/strict';
import { distance, tolerance } from './distance.mjs';

test('identique', () => assert.equal(distance('ampoule', 'ampoule'), 0));
test('une lettre en trop, en moins, changée', () => {
  assert.equal(distance('ampoul', 'ampoule'), 1);
  assert.equal(distance('livraizon', 'livraison'), 1);
  assert.equal(distance('comande', 'commande'), 1);
});
test('transposition = 1', () => assert.equal(distance('lviraison', 'livraison'), 1));
test('coupe au-delà de max', () => assert.equal(distance('abc', 'xyz', 1), 2));
test('tolérance selon la longueur : aucune correction sous 6 lettres', () => {
  assert.equal(tolerance(5), 0);
  assert.equal(tolerance(6), 1);
  assert.equal(tolerance(8), 1);
  assert.equal(tolerance(9), 2);
});

test('lettre en trop et inversion au même endroit : 2 (Damerau complet)', () => {
  assert.equal(distance('prouydit', 'produit'), 2);
  assert.equal(distance('prouydit', 'produit', 2), 2);
  assert.equal(distance('ca', 'abc'), 2);
});
