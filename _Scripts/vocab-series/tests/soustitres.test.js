const test = require('node:test');
const assert = require('node:assert/strict');
const { parseASS, parseVTT, parseSousTitres, lignesActives } = require('../extension/lib/soustitres.js');

const ASS = `[Script Info]
Title: test
ScriptType: v4.00+

[V4+ Styles]
Format: Name, Fontname, Fontsize
Style: Default,Arial,20

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:05.00,0:00:07.50,Default,,0,0,0,,Whatever, I'd rather eat.
Dialogue: 0,0:00:01.00,0:00:03.00,Default,,0,0,0,,{\\i1}Happiness{\\i0} is a\\Nwonderful\\hthing.
Dialogue: 0,0:00:02.00,0:00:04.00,Sign,,0,0,0,,{\\p1}m 0 0 l 100 0 100 100{\\p0}
Dialogue: 0,0:00:08.00,0:00:09.00,Default,,0,0,0,,{\\an8}
Comment: 0,0:00:10.00,0:00:11.00,Default,,0,0,0,,not shown
Dialogue: 0,1:02:03.25,1:02:04.00,Default,,0,0,0,,Late line
`;

test('parseASS keeps dialogue text, strips tags, sorts by start', () => {
  assert.deepEqual(parseASS(ASS), [
    { debut: 1, fin: 3, texte: 'Happiness is a wonderful thing.' },
    { debut: 5, fin: 7.5, texte: "Whatever, I'd rather eat." },
    { debut: 3723.25, fin: 3724, texte: 'Late line' },
  ]);
});

test('parseASS follows the Format line when Text is not the tenth field', () => {
  const court = '[Events]\nFormat: Start, End, Text\nDialogue: 0:00:01.00,0:00:02.00,Hi, there, friend\n';
  assert.deepEqual(parseASS(court), [{ debut: 1, fin: 2, texte: 'Hi, there, friend' }]);
});

test('parseASS returns nothing without an Events section', () => {
  assert.deepEqual(parseASS('[Script Info]\nTitle: x\n'), []);
});

const VTT = `WEBVTT

NOTE a comment
that spans lines

STYLE
::cue { color: yellow }

1
00:00:01.000 --> 00:00:02.500 align:start position:10%
<i>Hello</i> &amp; welcome

00:03.000 --> 00:04.000
<c.yellow>Second</c>
line two
`;

test('parseVTT reads cues, both timing forms, strips tags and entities', () => {
  assert.deepEqual(parseVTT(VTT), [
    { debut: 1, fin: 2.5, texte: 'Hello & welcome' },
    { debut: 3, fin: 4, texte: 'Second line two' },
  ]);
});

test('parseSousTitres dispatches on the format, and sniffs when unknown', () => {
  assert.equal(parseSousTitres(ASS, 'ass').length, 3);
  assert.equal(parseSousTitres(VTT, 'vtt').length, 2);
  assert.equal(parseSousTitres(VTT, undefined).length, 2);
  assert.equal(parseSousTitres(ASS, '').length, 3);
  assert.deepEqual(parseSousTitres('garbage', 'srt'), []);
});

test('lignesActives returns every line on screen at time t', () => {
  const lignes = [
    { debut: 1, fin: 3, texte: 'a' },
    { debut: 2, fin: 4, texte: 'b' },
    { debut: 5, fin: 6, texte: 'c' },
  ];
  assert.deepEqual(lignesActives(lignes, 0.5), []);
  assert.deepEqual(lignesActives(lignes, 1), [0]);
  assert.deepEqual(lignesActives(lignes, 2.5), [0, 1]);
  assert.deepEqual(lignesActives(lignes, 3), [1]);
  assert.deepEqual(lignesActives(lignes, 4.5), []);
});
