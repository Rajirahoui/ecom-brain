import test from 'node:test';
import assert from 'node:assert/strict';
import { creerDetecteur } from './produits.mjs';
import { jetons } from './normaliser.mjs';

const det = creerDetecteur([
  { handle: 'atelier-27', nom: 'Atelier 27', surnoms: ['atelier'] },
  { handle: 'halo-lin', nom: 'Halo Lin', surnoms: ['halo'] },
  { handle: 'colonne-183', nom: 'Colonne 183', surnoms: ['colonne'] }
]);

test('nom complet : le plus long gagne', () => {
  const r = det(jetons('la Atelier 27 fait quelle taille'));
  assert.equal(r.handle, 'atelier-27');
  assert.equal(r.indices.size, 2);
});
test('surnom avec une faute', () => assert.equal(det(jetons('la colone elle est haute ?')).handle, 'colonne-183'));
test('un seul mot d’un nom composé ne suffit pas', () => assert.equal(det(jetons('c’est du lin ?')), null));
test('aucun produit', () => assert.equal(det(jetons('délai de livraison')), null));
