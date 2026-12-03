// node --test _Scripts/test_chatgpt_onglet.mjs
// ChatGPT connecté ne sert qu'un chargement de page à la fois (constaté le 2026-12-03) :
// un 2e onglet chatgpt.com reste bloqué sur sa requête, et le robot croyait ChatGPT déconnecté.
// Le robot réutilise donc UN onglet chatgpt.com et ferme les autres.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { repartirOnglets } from './chatgpt_onglet.mjs';

test('garde le premier onglet chatgpt.com et ferme les autres', () => {
  const r = repartirOnglets(['about:blank', 'https://chatgpt.com/', 'https://example.com/', 'https://chatgpt.com/c/abc']);
  assert.deepEqual(r, { garder: 1, fermer: [3] });
});

test('aucun onglet chatgpt.com : rien à garder ni à fermer', () => {
  assert.deepEqual(repartirOnglets(['about:blank', 'https://example.com/']), { garder: -1, fermer: [] });
});

test('un onglet resté bloqué (titre vide, même URL) compte comme un onglet chatgpt.com à fermer', () => {
  assert.deepEqual(repartirOnglets(['https://chatgpt.com/', 'https://chatgpt.com/']), { garder: 0, fermer: [1] });
});

test('les sous-domaines et les autres sites ne comptent pas', () => {
  const r = repartirOnglets(['https://auth.openai.com/log-in', 'https://cdn.platform.openai.com/x', 'https://notchatgpt.com/', 'https://chatgpt.com/']);
  assert.deepEqual(r, { garder: 3, fermer: [] });
});
