import test from 'node:test';
import assert from 'node:assert/strict';
import { delaiFrappe, decouper } from './rythme.mjs';

const fixe = v => () => v;

test('réponse courte : entre 1,5 et 3,5 s', () => {
  for (const a of [0, 0.5, 0.999]) {
    const d = delaiFrappe('Oui, elle est fournie.', fixe(a));
    assert.ok(d >= 1500 && d <= 3500, String(d));
  }
});
test('plafond de 9 s', () => assert.ok(delaiFrappe('x'.repeat(2000), fixe(0.999)) <= 9000));
test('plus long, plus lent', () => {
  assert.ok(delaiFrappe('a'.repeat(300), fixe(0.5)) > delaiFrappe('a'.repeat(30), fixe(0.5)));
});
test('au-delà de deux phrases : deux messages', () => {
  assert.deepEqual(decouper('Un. Deux. Trois. Quatre.'), ['Un. Deux.', 'Trois. Quatre.']);
  assert.deepEqual(decouper('Un. Deux. Trois.'), ['Un. Deux.', 'Trois.']);
});
test('deux phrases restent ensemble', () => assert.deepEqual(decouper('Un. Deux.'), ['Un. Deux.']));
test('ne coupe jamais une adresse mail', () => {
  assert.deepEqual(decouper('Écrivez à contact@estrora.com. Nous répondons vite.'), ['Écrivez à contact@estrora.com. Nous répondons vite.']);
});
