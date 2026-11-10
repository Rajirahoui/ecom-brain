const test = require('node:test');
const assert = require('node:assert/strict');
const { guidDePlay, extrairePistes, pistesAnglaises, meilleurePiste } = require('../extension/lib/playback.js');

test('guidDePlay reads the episode id from a play URL', () => {
  assert.equal(guidDePlay('https://www.crunchyroll.com/playback/v3/GRDKJZ81Y/web/chrome/play'), 'GRDKJZ81Y');
  assert.equal(guidDePlay('https://www.crunchyroll.com/playback/v2/G4VUQ1ZKW/web/firefox/play?x=1'), 'G4VUQ1ZKW');
  assert.equal(guidDePlay('https://cr-play-service.prd.crunchyrollsvc.com/v1/GRDKJZ81Y/web/chrome/play'), 'GRDKJZ81Y');
});

test('guidDePlay ignores other URLs', () => {
  assert.equal(guidDePlay('https://www.crunchyroll.com/content/v2/cms/objects/GRDKJZ81Y'), null);
  assert.equal(guidDePlay('https://www.crunchyroll.com/playback/v3/GRDKJZ81Y/web/chrome/play/extra'), null);
  assert.equal(guidDePlay(''), null);
  assert.equal(guidDePlay(undefined), null);
});

test('extrairePistes keeps every track with a url, subtitles and captions alike', () => {
  const json = {
    subtitles: {
      'en-US': { format: 'ass', language: 'en-US', url: 'https://a/signs.ass' },
      none: { format: 'none', language: 'none' },
    },
    captions: {
      'en-US': { format: 'vtt', language: 'en-US', url: 'https://a/cc.vtt' },
    },
  };
  assert.deepEqual(extrairePistes(json), [
    { langue: 'en-US', format: 'ass', url: 'https://a/signs.ass', source: 'subtitles' },
    { langue: 'en-US', format: 'vtt', url: 'https://a/cc.vtt', source: 'captions' },
  ]);
});

test('extrairePistes also accepts a list of tracks', () => {
  const json = { subtitles: [{ language: 'en-US', format: 'vtt', url: 'https://a/en.vtt' }, { language: 'de-DE' }] };
  assert.deepEqual(extrairePistes(json), [{ langue: 'en-US', format: 'vtt', url: 'https://a/en.vtt', source: 'subtitles' }]);
});

test('extrairePistes returns null when there is nothing usable', () => {
  assert.equal(extrairePistes(null), null);
  assert.equal(extrairePistes('text'), null);
  assert.equal(extrairePistes({ token: 'x' }), null);
  assert.equal(extrairePistes({ subtitles: { none: { format: 'none' } } }), null);
});

test('pistesAnglaises keeps English tracks, en-US first, original order otherwise', () => {
  const fr = { langue: 'fr-FR', format: 'ass', url: 'f', source: 'subtitles' };
  const gb = { langue: 'en-GB', format: 'vtt', url: 'g', source: 'subtitles' };
  const usSigns = { langue: 'en-US', format: 'ass', url: 's', source: 'subtitles' };
  const usCc = { langue: 'en-US', format: 'vtt', url: 'c', source: 'captions' };
  assert.deepEqual(pistesAnglaises([fr, gb, usSigns, usCc]), [usSigns, usCc, gb]);
  assert.deepEqual(pistesAnglaises([fr]), []);
  assert.deepEqual(pistesAnglaises(null), []);
});

test('meilleurePiste picks the track with the most lines, first on a tie', () => {
  const signes = { piste: { url: 's' }, lignes: [1, 2, 3] };
  const cc = { piste: { url: 'c' }, lignes: new Array(400).fill(0) };
  const autre = { piste: { url: 'o' }, lignes: new Array(400).fill(0) };
  assert.equal(meilleurePiste([signes, cc, autre]), cc);
  assert.equal(meilleurePiste([{ piste: {}, lignes: [] }]), null);
  assert.equal(meilleurePiste([]), null);
});
