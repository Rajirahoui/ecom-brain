import test from 'node:test';
import assert from 'node:assert/strict';
import { remplir } from './gabarit.mjs';

test('remplace et met la majuscule initiale', () => {
  assert.equal(
    remplir('{Designation} mesure {dimensions}.', { designation: 'l’abat-jour Atelier 27', dimensions: '27 cm de diamètre' }),
    'L’abat-jour Atelier 27 mesure 27 cm de diamètre.'
  );
});
test('clé en camelCase', () => assert.equal(remplir('{salleDeBain}', { salleDeBain: 'Non.' }), 'Non.'));
test('valeur manquante : erreur qui nomme la clé', () => assert.throws(() => remplir('{prix}', {}), /prix/));
test('texte sans accolade inchangé', () => assert.equal(remplir('Bonjour.', {}), 'Bonjour.'));

test('contracte « de le » et « à le » devant une valeur insérée', () => {
  const v = { designation: 'le lampadaire Colonne 183', autre: 'la lampe Halo', plusieurs: 'les abat-jour' };
  assert.equal(remplir('Le prix de {designation}.', v), 'Le prix du lampadaire Colonne 183.');
  assert.equal(remplir('Pensez à {designation}.', v), 'Pensez au lampadaire Colonne 183.');
  assert.equal(remplir('La taille de {plusieurs}.', v), 'La taille des abat-jour.');
  assert.equal(remplir('Le prix de {autre}.', v), 'Le prix de la lampe Halo.');
  assert.equal(remplir('Avant de le brancher, {designation}.', v), 'Avant de le brancher, le lampadaire Colonne 183.');
});
