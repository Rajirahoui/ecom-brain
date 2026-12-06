// node --test _Scripts/test_chatgpt_devinette_mode.mjs
// Jeu des devinettes : chaque texte part dans un CHAT ÉPHÉMÈRE « Non personnalisé » (Raji, 2026-12-06 :
// « utilise à chaque fois chat éphémère, comme ça c'est vraiment une conv sans data »).
// Rien n'est envoyé si la page ne prouve pas les deux à la fois.
// Textes relevés sur chatgpt.com le 2026-12-06 (compte connecté, interface française).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { URL_CONVERSATION, estBoutonPersonnalisation, modeGaranti, attendre } from './chatgpt_devinette_mode.mjs';

const NON_PERSO = 'Personnalisation Chat éphémère Ce chat ignorera la mémoire, les plugins et les instructions personnalisées, et il n’apparaîtra pas dans votre historique Moyen';
const PERSO = 'Personnalisation Chat éphémère Ce chat peut faire référence à la mémoire, aux plugins et aux instructions personnalisées, mais il n’apparaîtra pas dans votre historique Moyen';

test('chaque conversation s’ouvre en chat éphémère, sans réglage à passer', () => {
  assert.equal(new URL(URL_CONVERSATION).searchParams.get('temporary-chat'), 'true');
  assert.equal(new URL(URL_CONVERSATION).hostname, 'chatgpt.com');
});

test('éphémère + « Non personnalisé » : mode garanti', () => {
  assert.equal(modeGaranti({ ephemere: true, banniere: NON_PERSO }), true);
});

test('éphémère mais « Personnalisé » (mémoire et instructions lues) : refusé', () => {
  assert.equal(modeGaranti({ ephemere: true, banniere: PERSO }), false);
});

test('pas de bouton « Désactiver le Chat éphémère » : refusé, même avec le bon texte', () => {
  assert.equal(modeGaranti({ ephemere: false, banniere: NON_PERSO }), false);
});

test('mémoire ignorée mais conversation gardée dans l’historique : refusé', () => {
  assert.equal(modeGaranti({ ephemere: true, banniere: 'Ce chat ignorera la mémoire, les plugins et les instructions personnalisées' }), false);
});

test('page vide ou illisible : refusé', () => {
  assert.equal(modeGaranti({ ephemere: true, banniere: '' }), false);
  assert.equal(modeGaranti({}), false);
});

test('le bouton du menu s’appelle « Personnalisation » depuis décembre 2026', () => {
  assert.equal(estBoutonPersonnalisation('Personnalisation'), true);
  assert.equal(estBoutonPersonnalisation('  Personnalisation \n'), true);
});

test('les anciens libellés du bouton marchent encore', () => {
  assert.equal(estBoutonPersonnalisation('Personnalisé'), true);
  assert.equal(estBoutonPersonnalisation('Non personnalisé'), true);
});

test('les autres boutons de la page ne sont pas pris pour lui', () => {
  for (const t of ['Personnaliser ChatGPT', 'Désactiver le Chat éphémère', 'Nouveau chat', '']) assert.equal(estBoutonPersonnalisation(t), false, t);
});

// Le bouton « Personnalisation » apparaît ~0,5 s après le champ de saisie, et son menu jusqu'à 1 s après le clic
// (mesuré le 2026-12-06) : un délai fixe de 700 ms ratait la bascule. On attend donc chaque étape.
test('attendre rend la première valeur vraie, sans attendre la fin', async () => {
  let n = 0;
  const v = await attendre(async () => (++n >= 3 ? 'menu' : null), { essais: 10, pas: 1 });
  assert.equal(v, 'menu');
  assert.equal(n, 3);
});

test('attendre abandonne après le nombre d’essais et rend une valeur fausse', async () => {
  let n = 0;
  const v = await attendre(async () => { n++; return false; }, { essais: 4, pas: 1 });
  assert.equal(v, false);
  assert.equal(n, 4);
});

test('attendre traite une erreur passagère de la page comme « pas encore »', async () => {
  let n = 0;
  const v = await attendre(async () => { if (++n < 2) throw new Error('page en chargement'); return true; }, { essais: 5, pas: 1 });
  assert.equal(v, true);
});
