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
