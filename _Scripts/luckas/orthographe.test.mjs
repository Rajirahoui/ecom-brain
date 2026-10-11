import test from 'node:test';
import assert from 'node:assert/strict';
import { motsDe, fautesMacOS, fautesLanguageTool } from './orthographe.mjs';

test('motsDe retire les élisions et garde les mots composés', () => {
  assert.deepEqual(motsDe('L’abat-jour n’est pas fourni, jusqu’à 9 jours.'), ['abat-jour', 'est', 'pas', 'fourni', 'à', 'jours']);
});

test('motsDe garde entiers les mots à apostrophe interne', () => {
  assert.deepEqual(motsDe('Parler à quelqu’un aujourd’hui'), ['Parler', 'à', 'quelqu’un', 'aujourd’hui']);
});

test('fautesMacOS accepte les apostrophes typographiques', { skip: process.platform !== 'darwin' }, async () => {
  assert.deepEqual(await fautesMacOS(['quelqu’un', 'aujourd’hui']), []);
});

test('fautesMacOS repère les fautes et respecte la liste blanche', { skip: process.platform !== 'darwin' }, async () => {
  const f = await fautesMacOS(['livraizon', 'ampoule', 'Estrora', 'suspention'], ['Estrora']);
  assert.deepEqual(f.sort(), ['livraizon', 'suspention']);
});

test('fautesLanguageTool rattache chaque erreur à son texte', async () => {
  const faux = async () => ({ ok: true, json: async () => ({ matches: [
    { offset: 10, length: 2, message: 'Accord', rule: { issueType: 'grammar' } },
    { offset: 0, length: 3, message: 'Style', rule: { issueType: 'style' } }
  ] }) });
  const r = await fautesLanguageTool(['Bonjour.', 'Ils est là.'], { fetch: faux });
  assert.deepEqual(r, [{ texte: 'Ils est là.', message: 'Accord', extrait: 'Il' }]);
});
