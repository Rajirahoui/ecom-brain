// Analyse consolidee : Amazon vagues 1+2, Reddit vagues 1+2, filtrage strict et verbatims.
import fs from 'node:fs';

const lire = (f) => { try { return JSON.parse(fs.readFileSync(f, 'utf8')); } catch { return []; } };

// ---------- AMAZON
const amz = [...lire('amazon-avis.json'), ...lire('amazon-avis2.json')]
  .filter(a => !a.filtre || a.filtre === 'critical');
const vusA = new Set();
const amzU = amz.filter(a => { const k = a.corps.slice(0, 90); if (vusA.has(k)) return false; vusA.add(k); return true; });

// ---------- REDDIT : filtrage strict, le fil ET le commentaire doivent parler luminaire
const LUM_FIL = /\b(light fixture|pendant|sconce|chandelier|ceiling light|lamp|lighting|canopy|bulb)\b/i;
const HORS = /\b(nosleep|BestofRedditorUpdates|NASCAR|news|respectthreads|TAZ|Nonsleep|SpinalTap|empyrion|Corepower|HFY|40kLore|BORUpdates|ItalyTravel|HerOneBag|Thetruthishere|TalesFromTheCreeps|mesoscale)\b/i;
const red = [...lire('reddit-fils.json'), ...lire('reddit-fils2.json')]
  .filter(f => !HORS.test(f.sub) && LUM_FIL.test(f.titre + ' ' + (f.self || '')));
const vusR = new Set();
const redC = [];
red.forEach(f => f.commentaires.forEach(c => {
  const k = c.texte.slice(0, 90);
  if (vusR.has(k) || !LUM_FIL.test(c.texte)) return;
  vusR.add(k);
  redC.push({ texte: c.texte, score: c.score, fil: f.titre, sub: f.sub });
}));

const THEMES = {
  'ROSACE / PLATINE':     /\b(canopy|ceiling plate|backplate|mounting plate|junction box|rosace|socle plafond|platine|cache-?piton)/i,
  'COTES FAUSSES':        /\b(dimensions? (are |were )?(wrong|inaccurate|off)|not the size|smaller than|larger than|listed as|advertised as|cotes?|dimensions? (inexact|fausse)|au lieu de|annoncé)/i,
  'MONTAGE / ÉLECTRIQUE': /\b(instructions|manual|wiring|wire|electrician|mount|bracket|screws?|anchor|install|montage|notice|visserie|cheville|électricien|branch|câbl|douille|DCL|domino)/i,
  'LUMIÈRE / LUMENS':     /\b(lumens?|too bright|too dim|glare|blinding|kelvin|warm white|cool white|dimm|light output|lumière|éclair|éblou|luminosité|intensité|scintill|grésill)/i,
  'AMPOULE':              /\b(bulb|socket|E26|E27|E14|G9|GU10|ampoule|culot)/i,
  'CASSE / EMBALLAGE':    /\b(arrived (broken|damaged)|shattered|cracked|packaging|packed|cassé|brisé|fracass|abîm|endommag|emball|carton|miettes)/i,
  'CORDON / HAUTEUR':     /\b(cord|shorten|lengthen|chain|rod|hang(ing)? height|câble|cordon|raccourci|rallonge|hauteur)/i,
  'QUALITÉ PERÇUE':       /\b(cheap|flimsy|plastic|looks nothing like|not as pictured|thin metal|toy|médiocre|plastique|non conforme|pas conforme|photos|chinois)/i,
};

function classe(items, label) {
  console.log(`\n${'='.repeat(78)}\n${label} — ${items.length} éléments\n`);
  const ex = {};
  for (const [k, re] of Object.entries(THEMES)) {
    const hits = items.filter(i => re.test(i.texte));
    ex[k] = hits;
    console.log(`  ${k.padEnd(22)} ${String(hits.length).padStart(4)}  (${Math.round(100 * hits.length / items.length)}%)`);
  }
  return ex;
}

const exA = classe(amzU.map(a => ({ texte: `${a.titre}. ${a.corps}`, note: a.note, prix: a.prix, produit: a.produit })), 'AMAZON — avis critiques dédoublonnés');
const exR = classe(redC, 'REDDIT — commentaires de fils réellement luminaire');

console.log(`\n${'='.repeat(78)}\nVERBATIMS REDDIT\n`);
for (const k of ['ROSACE / PLATINE', 'MONTAGE / ÉLECTRIQUE', 'CORDON / HAUTEUR', 'QUALITÉ PERÇUE', 'LUMIÈRE / LUMENS']) {
  console.log(`\n### ${k}`);
  exR[k].sort((a, b) => b.score - a.score).slice(0, 5)
    .forEach(e => console.log(`  [${e.score}pts r/${e.sub}] « ${e.texte.slice(0, 420)} »`));
}
fs.writeFileSync('exemples2.json', JSON.stringify({ amazon: exA, reddit: exR }, null, 1));
