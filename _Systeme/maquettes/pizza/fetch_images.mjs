// fetch_images.mjs — récupère des candidats photo libres pour chaque emplacement
// de la maquette, via Openverse (pas de clé, licences commerciales).
// Usage : node fetch_images.mjs            (télécharge dans img/_candidats/<slot>/)
//
// On ne choisit rien ici : le script ramasse, le tri se fait à l'œil ensuite.
import { mkdirSync, writeFileSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const ICI = dirname(fileURLToPath(import.meta.url));
const SORTIE = join(ICI, 'img', '_candidats');

// second jeu de requêtes : les premières laissent des emplacements vides
const SLOTS = [
  ['pizza-hero',      'neapolitan pizza margherita top view'],
  ['pizza-margherita','pizza margherita basil'],
  ['pizza-marinara',  'pizza marinara tomato garlic no cheese'],
  ['pizza-quattro',   'white pizza four cheeses'],
  ['pizza-diavola',   'spicy pizza chili peppers'],
  ['pizza-ortolana',  'vegetable pizza zucchini peppers'],
  ['pizza-tartufo',   'truffle mushroom pizza'],
  ['chambre-froide',  'pizza dough balls proofing tray'],
  ['braises',         'wood fire embers glowing coals'],
  ['pizza-four',      'pizza baking wood fired oven'],
  ['four-bouche',     'wood fired pizza oven flames'],
  ['mains-pate',      'stretching pizza dough on marble'],
  ['sauce-bol',       'crushed san marzano tomatoes bowl'],
  ['mozza-lait',      'fresh mozzarella fior di latte'],
  ['comptoir',        'pizzeria interior marble counter'],
  ['pate',            'pizza dough flour marble'],
  ['pizza-hero',      'pizza margherita'],
  ['pizza-hero',      'pizza overhead wooden table'],
  ['chambre-froide',  'pizza dough balls'],
  ['chambre-froide',  'bread dough proofing container'],
  ['mains-pate',      'kneading dough hands'],
  ['mains-pate',      'pizzaiolo hands dough'],
  ['sauce-bol',       'tomato sauce bowl'],
  ['sauce-bol',       'tomato passata'],
  ['comptoir',        'pizzeria counter'],
  ['comptoir',        'restaurant interior brick oven'],
  ['braises',         'burning embers charcoal'],
  ['mozza-lait',      'mozzarella cheese balls'],
  ['pizza-diavola',   'pizza with chili peppers'],
  ['pizza-marinara',  'pizza tomato oregano']
];

// cc0 et pdm d'abord : aucune attribution à porter dans la page
const RANG = { cc0: 0, pdm: 1, by: 2, 'by-sa': 3 };

const dors = ms => new Promise(r => setTimeout(r, ms));

async function cherche(q){
  const url = 'https://api.openverse.org/v1/images/?' + new URLSearchParams({
    q, license_type: 'commercial', page_size: '20', mature: 'false'
  });
  const r = await fetch(url, { headers: { 'User-Agent': 'EcomBrain-maquette/1.0' } });
  if (!r.ok) throw new Error('openverse ' + r.status);
  const d = await r.json();
  return (d.results || [])
    .filter(x => x.url && (x.width || 0) >= 700)
    .sort((a, b) => (RANG[a.license] ?? 9) - (RANG[b.license] ?? 9) || (b.width || 0) - (a.width || 0))
    .slice(0, 6);
}

const journal = [];
for (const [slot, q] of SLOTS) {
  const dir = join(SORTIE, slot);
  mkdirSync(dir, { recursive: true });
  let res = [];
  try { res = await cherche(q); }
  catch (e) { console.log(slot, '— recherche échouée :', e.message); continue; }

  let i = 0;
  for (const r of res) {
    const ext = (r.url.match(/\.(jpe?g|png|webp)(\?|$)/i) || [, 'jpg'])[1].toLowerCase();
    const nom = `${String(i).padStart(2, '0')}-${(r.id||'x').slice(0,6)}-${r.license}.${ext}`;
    const dest = join(dir, nom);
    if (existsSync(dest)) { i++; continue; }
    try {
      const img = await fetch(r.url, { headers: { 'User-Agent': 'EcomBrain-maquette/1.0' } });
      if (!img.ok) continue;
      const buf = Buffer.from(await img.arrayBuffer());
      if (buf.length < 20000) continue;                 // vignette : sans intérêt
      writeFileSync(dest, buf);
      journal.push({ slot, fichier: nom, licence: r.license, titre: r.title, source: r.foreign_landing_url, createur: r.creator });
      i++;
    } catch {}
    await dors(220);                                    // cadence polie
  }
  console.log(slot.padEnd(18), i, 'candidats');
}

writeFileSync(join(SORTIE, 'sources.json'), JSON.stringify(journal, null, 2));
console.log('\njournal des sources :', join(SORTIE, 'sources.json'), '—', journal.length, 'fichiers');
