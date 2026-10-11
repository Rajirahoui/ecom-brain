import test from 'node:test';
import assert from 'node:assert/strict';
import { typographier } from './typographie.mjs';

const FINE = ' ', INSEC = ' ';

test('apostrophe typographique', () => assert.equal(typographier("l'ampoule"), 'l’ampoule'));
test('espace fine avant ? ! ;', () => {
  assert.equal(typographier('Oui ?'), `Oui${FINE}?`);
  assert.equal(typographier('Oui?'), `Oui${FINE}?`);
  assert.equal(typographier('Bonjour !'), `Bonjour${FINE}!`);
});
test('insécable avant : et entre nombre et unité', () => {
  assert.equal(typographier('Délai : 2 jours'), `Délai${INSEC}: 2${INSEC}jours`);
  assert.equal(typographier('27 cm et 60 W.'), `27${INSEC}cm et 60${INSEC}W.`);
});
test('idempotent', () => {
  const t = typographier("Délai : 2 à 9 jours. D'accord ?");
  assert.equal(typographier(t), t);
});
test('ne touche pas au mail', () => assert.equal(typographier('Écrivez à contact@estrora.com.'), 'Écrivez à contact@estrora.com.'));

test('insécable entre nombre et ans, mois', () => {
  assert.equal(typographier('garantis 2 ans et 6 mois.'), 'garantis 2 ans et 6 mois.');
});
