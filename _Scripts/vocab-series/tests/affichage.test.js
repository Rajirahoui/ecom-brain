const test = require('node:test');
const assert = require('node:assert/strict');
const { cleMot, segments, lignesAMontrer, motsATraduire, choisirContenu } = require('../extension/lib/affichage.js');

test('cleMot matches the host normalization', () => {
  assert.equal(cleMot('  I’d   Rather '), "i'd rather");
  assert.equal(cleMot('WHATEVER'), 'whatever');
});

test('segments marks each expression once, longest first, keeping the original text', () => {
  assert.deepEqual(segments('Whatever. I’d rather eat.', ["I'd rather", 'whatever', 'rather']), [
    { texte: 'Whatever', mot: true },
    { texte: '. ', mot: false },
    { texte: 'I’d rather', mot: true },
    { texte: ' eat.', mot: false },
  ]);
});

test('segments respects word boundaries and repeated words', () => {
  assert.deepEqual(segments('the cathedral cat, cat', ['cat']), [
    { texte: 'the cathedral ', mot: false },
    { texte: 'cat', mot: true },
    { texte: ', ', mot: false },
    { texte: 'cat', mot: true },
  ]);
});

test('segments without expressions returns the whole text', () => {
  assert.deepEqual(segments('Hello', []), [{ texte: 'Hello', mot: false }]);
  assert.deepEqual(segments('', ['x']), []);
});

test('lignesAMontrer keeps the last line on screen between two lines', () => {
  const lignes = [
    { debut: 1, fin: 2 }, { debut: 3, fin: 5 }, { debut: 4, fin: 6 }, { debut: 8, fin: 9 },
  ];
  assert.deepEqual(lignesAMontrer(lignes, 0.5), { courantes: [], avant: [] });
  assert.deepEqual(lignesAMontrer(lignes, 1.5), { courantes: [0], avant: [] });
  assert.deepEqual(lignesAMontrer(lignes, 2.5), { courantes: [0], avant: [] });
  assert.deepEqual(lignesAMontrer(lignes, 4.5), { courantes: [1, 2], avant: [0] });
  assert.deepEqual(lignesAMontrer(lignes, 7), { courantes: [2], avant: [1, 0] });
});

test('lignesAMontrer caps the history, most recent first', () => {
  const lignes = Array.from({ length: 50 }, (_, i) => ({ debut: i, fin: i + 0.5 }));
  const r = lignesAMontrer(lignes, 49.2, 30);
  assert.deepEqual(r.courantes, [49]);
  assert.equal(r.avant.length, 30);
  assert.equal(r.avant[0], 48);
});

test('motsATraduire keeps every word of short lines too, except articles, pronouns and speaker names', () => {
  assert.deepEqual(motsATraduire('[ZOROME gasps] Hey, are you okay?', new Set()), ['gasps', 'Hey', 'are', 'okay']);
  assert.deepEqual(motsATraduire("I don't know.", new Set()), ["don't", 'know']);
  assert.deepEqual(motsATraduire('Oh, no.', new Set()), ['Oh', 'no']);
  assert.deepEqual(motsATraduire('[MYSTERIOUS WOMAN A] Whatever. I’d rather eat.', new Set(['eat'])), ['Whatever', 'I’d', 'rather']);
});

test('motsATraduire keeps his and he\'s, which Raji confuses, and dedupes', () => {
  assert.deepEqual(motsATraduire("He's his own boss. Run, run, RUN!", new Set()), ["He's", 'his', 'own', 'boss', 'Run']);
  assert.deepEqual(motsATraduire('♪', new Set()), []);
});

test('choisirContenu prefers Claude, falls back to the instant translation', () => {
  const claude = { traduction: 'Claude', mots: [{ en: 'a', fr: 'b' }] };
  const rapide = { traduction: 'Chrome', mots: [{ en: 'c', fr: 'd' }] };
  assert.deepEqual(choisirContenu(claude, rapide), { ...claude, rapide: false });
  assert.deepEqual(choisirContenu(undefined, rapide), { ...rapide, rapide: true });
  assert.equal(choisirContenu(undefined, undefined), null);
});

test('lignesAMontrer keeps a short line said during a longer one in the history', () => {
  const lignes = [
    { debut: 10, fin: 14 },   // réplique longue
    { debut: 11, fin: 11.8 }, // « Hm? » dit par-dessus
    { debut: 15, fin: 16 },
  ];
  assert.deepEqual(lignesAMontrer(lignes, 11.5), { courantes: [0, 1], avant: [] });
  assert.deepEqual(lignesAMontrer(lignes, 12), { courantes: [0], avant: [1] });
  assert.deepEqual(lignesAMontrer(lignes, 15.5), { courantes: [2], avant: [1, 0] });
});
