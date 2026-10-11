import test from 'node:test';
import assert from 'node:assert/strict';
import { creerIndex } from './index.mjs';

const idx = creerIndex([
  { id: 'livraison-delai', termes: ['delai', 'livraison'] },
  { id: 'livraison-delai', termes: ['quand', 'recevoir', 'commande'] },
  { id: 'livraison-frais', termes: ['frais', 'livraison'] },
  { id: 'retour-delai', termes: ['delai', 'retour'] }
]);

test('formulation identique : score 1', () => {
  const [a] = idx.noter(['frais', 'livraison']);
  assert.equal(a.id, 'livraison-frais');
  assert.ok(Math.abs(a.score - 1) < 1e-9);
});
test('une ligne par intention, triée', () => {
  const r = idx.noter(['quand', 'recevoir', 'commande']);
  assert.equal(r[0].id, 'livraison-delai');
  assert.equal(new Set(r.map(x => x.id)).size, r.length);
  for (let i = 1; i < r.length; i++) assert.ok(r[i - 1].score >= r[i].score);
});
test('un mot inconnu fait baisser le score', () => {
  const a = idx.noter(['frais', 'livraison'])[0].score;
  const b = idx.noter(['frais', 'livraison', 'zzz'])[0].score;
  assert.ok(b < a);
});
test('aucun terme commun : liste vide', () => assert.deepEqual(idx.noter(['zzz']), []));

test('couverture : part de la question comprise par la meilleure formulation', () => {
  const [a] = idx.noter(['frais', 'livraison']);
  assert.ok(Math.abs(a.couverture - 1) < 1e-9);
  const [b] = idx.noter(['frais', 'zzz']);
  assert.ok(b.couverture < 0.5, String(b.couverture));
});

test('couverture : un mot connu de la base, même absent de la formulation gagnante, compte comme compris', () => {
  const [a] = idx.noter(['frais', 'livraison', 'retour']);
  assert.equal(a.id, 'livraison-frais');
  assert.ok(Math.abs(a.couverture - 1) < 1e-9, String(a.couverture));
});
