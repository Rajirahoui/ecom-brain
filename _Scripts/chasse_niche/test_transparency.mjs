// Tests du client Transparency : un seul Chrome pour toute la passe (Raji, 2026-11-02 : « c'est pas normal que tes sessions Chrome ont 40 Go »).
// Lancer : node --test _Scripts/chasse_niche/test_transparency.mjs
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { ARGS_CHROME, partager, enParallele, pireErreur } from './transparency.mjs';

// Fonctions que Playwright coupe lui-même dans Chrome : Chrome ne garde que la dernière option --disable-features.
function fonctionsDePlaywright() {
  const require = createRequire('/Users/redle/.claude/mcp-servers/playwright-google/node_modules/');
  const source = readFileSync(require.resolve('playwright-core/lib/coreBundle'), 'utf8');
  const bloc = source.slice(source.indexOf('disabledFeatures = ['), source.indexOf('].filter(Boolean)', source.indexOf('disabledFeatures = [')));
  return [...bloc.matchAll(/"([A-Za-z0-9]+)"/g)].map(m => m[1]);
}

test('Chrome sans les deux menus cachés de la barre d\'adresse, réglages de Playwright gardés', () => {
  const options = ARGS_CHROME.filter(a => a.startsWith('--disable-features='));
  assert.equal(options.length, 1);
  const coupees = options[0].slice('--disable-features='.length).split(',');
  for (const f of ['WebUIOmniboxPopup', 'WebUIOmniboxAimPopup']) assert.ok(coupees.includes(f), f);
  const playwright = fonctionsDePlaywright();
  assert.ok(playwright.length >= 10, `liste de Playwright introuvable (${playwright.length})`);
  for (const f of playwright) assert.ok(coupees.includes(f), `Playwright coupe aussi ${f} : l'ajouter à ARGS_CHROME`);
});

test('le lot se partage en parts qui se suivent, une par onglet', () => {
  assert.deepEqual(partager(['a', 'b', 'c', 'd', 'e'], 2), [['a', 'b', 'c'], ['d', 'e']]);
  assert.deepEqual(partager(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'], 4), [['a', 'b'], ['c', 'd'], ['e', 'f'], ['g', 'h']]);
  assert.deepEqual(partager(['a'], 20), [['a']]);
  assert.deepEqual(partager([], 20), []);
});

test('les onglets partent un par un, étalés sur les 15 s ; les résultats gardent l\'ordre du lot', async () => {
  const attentes = [];
  const { lignes, erreurs } = await enParallele([['a', 'b'], ['c', 'd'], ['e', 'f'], ['g', 'h']], async (part, sortie) => {
    // le premier onglet finit le dernier : l'ordre du lot doit tenir quand même
    if (part[0] === 'a') await new Promise(r => setTimeout(r, 30));
    for (const mot of part) sortie.push({ mot });
  }, { ecartMs: 15000, attendre: async ms => { attentes.push(ms); } });
  assert.deepEqual(attentes, [3750, 7500, 11250]);
  assert.deepEqual(lignes.map(l => l.mot), ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']);
  assert.deepEqual(erreurs, []);
});

test('un onglet freiné laisse finir les autres, et ses résultats déjà lus sont gardés', async () => {
  const { lignes, erreurs } = await enParallele([['a', 'b'], ['c', 'd']], async (part, sortie) => {
    sortie.push({ mot: part[0] });
    if (part[0] === 'a') throw new Error('HTTP 429');
    sortie.push({ mot: part[1] });
  }, { ecartMs: 15000, attendre: async () => {} });
  assert.deepEqual(lignes.map(l => l.mot), ['a', 'c', 'd']);
  assert.deepEqual(erreurs.map(e => e.message), ['HTTP 429']);
});

test('l\'arrêt rendu à la passe : erreur inattendue, puis réponse illisible, puis frein', () => {
  const frein = new Error('HTTP 429'), illisible = new Error('réponse illisible'), panne = new Error('panne');
  assert.equal(pireErreur([]), null);
  assert.equal(pireErreur([frein]), frein);
  assert.equal(pireErreur([frein, illisible]), illisible);
  assert.equal(pireErreur([frein, panne, illisible]), panne);
});
