import test from 'node:test';
import assert from 'node:assert/strict';
import { motifsInterdits } from './lint.mjs';

test('texte propre', () => assert.deepEqual(motifsInterdits('Votre colis arrive en 2 à 9 jours ouvrés.'), []));
test('chaque motif interdit est nommé', () => {
  assert.deepEqual(motifsInterdits('Livré — vite'), ['tiret long']);
  assert.deepEqual(motifsInterdits('Notre fournisseur expédie.'), ['revente']);
  assert.deepEqual(motifsInterdits('N’hésitez pas à revenir.'), ['formule de centre d’appel']);
  assert.deepEqual(motifsInterdits('Super !!'), ['exclamations en série']);
  assert.deepEqual(motifsInterdits('Merci 😊'), ['émoji']);
  assert.deepEqual(motifsInterdits('Ce n’est pas un plafonnier, c’est une suspension.'), ['antithèse']);
  assert.deepEqual(motifsInterdits('Je suis un humain.'), ['se dit humain']);
  assert.deepEqual(motifsInterdits('Je reviens de pause.'), ['vie inventée']);
});
