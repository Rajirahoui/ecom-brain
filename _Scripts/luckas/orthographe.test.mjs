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

test('fautesLanguageTool garde les règles françaises « uncategorized » et ignore le style', async () => {
  const faux = async () => ({ ok: true, json: async () => ({ matches: [
    { offset: 0, length: 3, message: 'Accord', rule: { id: 'ETRE_VPPA_OU_ADJ', issueType: 'uncategorized', category: { id: 'CAT_GRAMMAIRE' } } },
    { offset: 4, length: 3, message: 'Répétition', rule: { id: 'FR_REPEATEDWORDS_X', issueType: 'style', category: { id: 'REPETITIONS_STYLE' } } },
    { offset: 4, length: 3, message: 'Virgule', rule: { id: 'PAS_DE_VIRGULE_STYLE', issueType: 'uncategorized', category: { id: 'PONCTUATION_STYLE_OS' } } },
    { offset: 0, length: 3, message: 'Ignorée', rule: { id: 'REGLE_IGNOREE', issueType: 'uncategorized', category: { id: 'MISC' } } }
  ] }) });
  const r = await fautesLanguageTool(['Ils est là.'], { fetch: faux, ignorer: ['REGLE_IGNOREE'] });
  assert.deepEqual(r, [{ texte: 'Ils est là.', message: 'Accord', extrait: 'Ils' }]);
});
