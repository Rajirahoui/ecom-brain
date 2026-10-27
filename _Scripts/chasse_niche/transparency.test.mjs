import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { reqAnnonces, reqSuggestions, reqDetail, ageJours, lireSuggestions, lireAnnonces, lireEntreePays } from './transparency.mjs';

const fx = nom => readFileSync(new URL(`./fixtures/${nom}`, import.meta.url), 'utf8');

test('reqAnnonces : domaine, France, 7 jours, Shopping', () => {
  const r = reqAnnonces({ domaine: 'beaumiroir.fr', aujourdhui: new Date('2026-10-27T12:00:00Z') });
  assert.deepEqual(r, { '2': 100, '3': { '6': 20261020, '7': 20261027, '8': [2250], '12': { '1': 'beaumiroir.fr', '2': true }, '14': [4] }, '7': { '1': 1, '2': 0, '3': 2250 } });
});

test('reqAnnonces : filtre annonceur', () => {
  const r = reqAnnonces({ annonceur: 'AR123', aujourdhui: new Date('2026-10-27T12:00:00Z') });
  assert.deepEqual(r['3']['13'], { '1': ['AR123'] });
  assert.equal(r['3']['12'], undefined);
});

test('reqSuggestions et reqDetail', () => {
  assert.deepEqual(reqSuggestions('miroir'), { '1': 'miroir', '2': 50, '3': 50 });
  assert.deepEqual(reqDetail('AR1', 'CR2'), { '1': 'AR1', '2': 'CR2', '5': { '1': 1, '2': 0, '3': 2250 } });
});

test('ageJours', () => assert.equal(ageJours('2026-07-29', new Date('2026-10-27T12:00:00Z')), 90));

test('import depuis node -e (sans argv[1]) : aucune erreur', () => {
  const r = spawnSync(process.execPath, ['-e', "import('./transparency.mjs').then(m => console.log(typeof m.reqAnnonces))"], { cwd: new URL('.', import.meta.url), encoding: 'utf8' });
  assert.equal(r.status, 0, r.stderr);
  assert.equal(r.stdout.trim(), 'function');
});

test('lireSuggestions : domaines de miroirs', () => {
  const s = lireSuggestions(fx('suggestions-miroir.json'));
  assert.ok(s.domaines.includes('beaumiroir.fr'));
  assert.ok(s.domaines.every(d => d === d.toLowerCase()));
});

test('lireAnnonces : triées de la plus ancienne à la plus récente, avec domaine', () => {
  const L = lireAnnonces(fx('annonces-beaumiroir.json'));
  assert.ok(L.length >= 1);
  assert.equal(L[0].domaine, 'beaumiroir.fr');
  assert.match(L[0].annonceur, /^AR\d+$/);
  assert.match(L[0].debutGlobal, /^\d{4}-\d{2}-\d{2}$/);
  for (let i = 1; i < L.length; i++) assert.ok(L[i - 1].debutGlobal <= L[i].debutGlobal);
});

test('lireAnnonces : filtre annonceur, domaine absent -> null', () => {
  const L = lireAnnonces(fx('annonces-annonceur.json'));
  assert.ok(L.length >= 1);
  assert.equal(L[0].domaine, null);
});

test('lireEntreePays : France lue dans le champ 17', () => {
  const e = lireEntreePays(fx('detail-beaumiroir.json'));
  assert.deepEqual(e, { debut: '2026-07-23', fin: '2026-10-27', affMin: 200000, affMax: 225000 });
});

test('lireEntreePays : pays absent -> null', () => assert.equal(lireEntreePays(fx('detail-beaumiroir.json'), 2826), null));

test('réponse HTML -> erreur « réponse illisible »', () => {
  assert.throws(() => lireAnnonces(fx('page-html.txt')), /réponse illisible/);
  assert.throws(() => lireEntreePays(fx('page-html.txt')), /réponse illisible/);
  assert.throws(() => lireSuggestions(fx('page-html.txt')), /réponse illisible/);
});

export { fx };
