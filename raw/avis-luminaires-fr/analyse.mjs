// Classe les corpus Amazon et Reddit par theme de douleur, et sort les verbatims.
import fs from 'node:fs';

const THEMES = {
  'TAILLE / DIMENSIONS': /\b(too small|too big|too large|undersized|oversized|size of|sizing|diameter|scale|proportion|taille|dimension|trop petit|trop grand|plus petit|diam[eè]tre|minuscule|encombrant)/i,
  'LUMIÈRE / ÉCLAIRAGE':  /\b(too bright|too dim|glare|glaring|blinding|warm white|cool white|kelvin|lumens?|dimmable|dimmer|light output|harsh light|lumi[eè]re|[ée]clair|[ée]blou|luminosit[ée]|intensit[ée]|scintill|clignot)/i,
  'MONTAGE / ÉLECTRIQUE': /\b(install|wiring|junction box|electrician|mount|bracket|screws?|anchor|ground wire|canopy|montage|monter|notice|visserie|chevilles?|percer|[ée]lectricien|branch|c[aâ]bl|douille|fixation|DCL|domino)/i,
  'AMPOULE':              /\b(bulb|socket|E26|E27|E14|GU10|ampoule|culot)/i,
  'CASSE / EMBALLAGE':    /\b(arrived broken|broken|cracked|shattered|damaged|packaging|packed|cass[ée]|bris[ée]|fracass|ab[iî]m|endommag|emball|carton|miettes)/i,
  'CONFORMITÉ / PHOTOS':  /\b(looks nothing like|not as pictured|cheap looking|flimsy|plastic|misleading|non conforme|pas conforme|diff[ée]rent|photos|descriptif|plastique|m[ée]diocre|chinois)/i,
  'DÉLAI':                /\b(shipping took|weeks to arrive|never arrived|d[ée]lai|semaines?|mois|jamais re[çc]u|toujours pas|attente|attends)/i,
  'SAV / REMBOURSEMENT':  /\b(customer service|refund|return|no response|service client|rembours|SAV|aucune r[ée]ponse|r[ée]pond|joindre|relance)/i,
};

function classe(textes, label) {
  const n = {}, ex = {};
  for (const k of Object.keys(THEMES)) { n[k] = 0; ex[k] = []; }
  for (const t of textes) {
    for (const [k, re] of Object.entries(THEMES)) {
      if (re.test(t.texte)) { n[k]++; ex[k].push(t); }
    }
  }
  console.log(`\n${'='.repeat(74)}\n${label} — ${textes.length} éléments\n`);
  for (const [k, v] of Object.entries(n).sort((a, b) => b[1] - a[1])) {
    console.log(`  ${k.padEnd(24)} ${String(v).padStart(4)}  (${Math.round(100 * v / textes.length)}%)`);
  }
  return ex;
}

// --- Amazon
const amz = JSON.parse(fs.readFileSync('amazon-avis.json', 'utf8'));
const amzC = amz.filter(a => a.filtre === 'critical').map(a => ({ texte: `${a.titre} ${a.corps}`, note: a.note, produit: a.produit }));
const exA = classe(amzC, 'AMAZON — avis critiques (1 à 3 étoiles)');

// --- Reddit, filtré sur les fils qui parlent vraiment de luminaire
const LUM = /\b(light|lighting|fixture|pendant|sconce|chandelier|lamp|bulb|luminaire)/i;
const red = JSON.parse(fs.readFileSync('reddit-fils.json', 'utf8')).filter(f => LUM.test(f.titre + ' ' + f.self));
const redC = [];
red.forEach(f => f.commentaires.forEach(c => redC.push({ texte: c.texte, score: c.score, fil: f.titre, sub: f.sub })));
console.log(`\nReddit : ${red.length} fils retenus sur luminaire (bruit écarté)`);
const exR = classe(redC, 'REDDIT — commentaires des fils luminaire');

fs.writeFileSync('exemples.json', JSON.stringify({ amazon: exA, reddit: exR }, null, 1));

console.log(`\n${'='.repeat(74)}\nVERBATIMS AMAZON — TAILLE, LUMIÈRE, MONTAGE, AMPOULE\n`);
for (const k of ['TAILLE / DIMENSIONS', 'LUMIÈRE / ÉCLAIRAGE', 'MONTAGE / ÉLECTRIQUE', 'AMPOULE']) {
  console.log(`\n### ${k}`);
  exA[k].slice(0, 8).forEach(e => console.log(`  [${e.note}] « ${e.texte.slice(0, 330)} »`));
}
