const test = require('node:test');
const assert = require('node:assert/strict');
const { choisirVoixBritannique, texteAPrononcer } = require('../extension/lib/voix.js');

const v = (name, lang) => ({ name, lang });

test('choisirVoixBritannique prefers Daniel, then Google UK, then any British voice', () => {
  assert.equal(choisirVoixBritannique([v('Samantha', 'en-US'), v('Flo (Anglais (R.-U.))', 'en-GB'), v('Daniel', 'en-GB')]).name, 'Daniel');
  assert.equal(choisirVoixBritannique([v('Google UK English Male', 'en-GB'), v('Flo', 'en-GB')]).name, 'Google UK English Male');
  assert.equal(choisirVoixBritannique([v('Samantha', 'en-US'), v('Flo', 'en_GB')]).name, 'Flo');
});

test('choisirVoixBritannique returns null without a British voice', () => {
  assert.equal(choisirVoixBritannique([v('Samantha', 'en-US'), v('Thomas', 'fr-FR')]), null);
  assert.equal(choisirVoixBritannique([]), null);
});

test('texteAPrononcer drops speaker names, sound tags and music notes', () => {
  assert.equal(texteAPrononcer('[ZOROME gasps] Hey, are you okay?'), 'Hey, are you okay?');
  assert.equal(texteAPrononcer('♪ La la ♪'), 'La la');
  assert.equal(texteAPrononcer('[KOKORO]'), '');
});
