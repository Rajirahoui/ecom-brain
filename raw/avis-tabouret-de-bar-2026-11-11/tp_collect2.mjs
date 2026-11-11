// Collecte Trustpilot via Chrome 9251. Sans compte, Trustpilot coupe à la page 10 :
// on balaie donc chaque filtre de note (stars=1..5), 10 pages chacun, et on dédoublonne.
// Si une session Trustpilot est ouverte dans le Chrome, la page 11+ passe et on prend tout.
// usage: node tp_collect2.mjs <domaine>
import { createRequire } from 'node:module';
import fs from 'node:fs';
const require = createRequire('C:/Users/redle/.claude/tools/chatgpt-auto/node_modules/');
const { chromium } = require('playwright-core');
const [,, DOM] = process.argv;
const out = `tp_${DOM.replace(/[^\w.-]/g, '_')}.json`;
const prev = fs.existsSync(out) ? JSON.parse(fs.readFileSync(out, 'utf8')).avis : [];
const b = await chromium.connectOverCDP('http://127.0.0.1:9251');
const page = b.contexts()[0].pages()[0];
const sleep = ms => new Promise(r => setTimeout(r, ms));
await page.goto('https://fr.trustpilot.com/review/' + DOM, { waitUntil: 'domcontentloaded', timeout: 60000 });
await sleep(2000);
const build = await page.evaluate(() => JSON.parse(document.querySelector('#__NEXT_DATA__').textContent).buildId);
const n = await page.evaluate(() => JSON.parse(document.querySelector('#__NEXT_DATA__').textContent).props.pageProps.businessUnit?.numberOfReviews);
const all = [...prev], seen = new Set(prev.map(v => v.id));
// OneDrive verrouille parfois le fichier pendant sa synchro (erreur UNKNOWN -4094) : on réessaie au lieu de planter.
const save = () => {
  const data = JSON.stringify({ domaine: DOM, collecte: new Date().toISOString(), total_annonce: n, avis: all }, null, 1);
  for (let t = 0; t < 10; t++) {
    try { fs.writeFileSync(out, data); return; }
    catch (e) { const until = Date.now() + 2000; while (Date.now() < until) {} }
  }
  console.log('écriture impossible, on continue');
};
async function get(p, stars, extra = {}) {
  return page.evaluate(async ({ build, dom, p, stars, extra }) => {
    const q = new URLSearchParams({ businessUnit: dom, languages: 'all', ...extra });
    if (p > 1) q.set('page', p); if (stars) q.set('stars', stars);
    const res = await fetch(`/_next/data/${build}/review/${dom}.json?${q}`, { headers: { 'x-nextjs-data': '1' } });
    if (!res.ok) return { status: res.status };
    const j = await res.json(); const pp = j.pageProps || {};
    return { status: 200, redirect: pp.__N_REDIRECT || null, total: pp.filters?.pagination?.totalPages,
      reviews: (pp.reviews || []).map(v => ({ id: v.id, note: v.rating, titre: v.title, texte: v.text, date: v.dates?.publishedDate, experience: v.dates?.experiencedDate, pays: v.consumer?.countryCode, reponse: v.reply?.message || null })) };
  }, { build, dom: DOM, p, stars, extra });
}
// Sans compte : chaque combinaison de filtres donne 10 pages. On croise note x période, puis note x mot cherché.
const MOTS = (process.env.MOTS || '').split(',').filter(Boolean);
const PASSES = [];
for (const stars of ['', '1', '2', '3', '4', '5']) PASSES.push([stars, {}]);
if (process.env.LARGE) {
  for (const stars of ['1', '2', '3', '4', '5']) for (const date of ['last30days', 'last3months', 'last6months', 'last12months']) PASSES.push([stars, { date }]);
  for (const m of MOTS) for (const stars of ['', '1', '2', '3', '4', '5']) PASSES.push([stars, { search: m }]);
}
for (const [stars, extra] of PASSES) {
  let pages = 9999;
  for (let p = 1; p <= pages; p++) {
    const r = await get(p, stars, extra);
    if (r.total) pages = r.total;
    if (r.redirect || r.status !== 200 || !r.reviews?.length) { console.log(DOM, 'stars', stars || 'tous', JSON.stringify(extra), 'arrêt page', p, 'total', all.length, r.redirect ? 'connexion demandée' : r.status); break; }
    for (const v of r.reviews) if (!seen.has(v.id)) { seen.add(v.id); all.push(v); }
    if (p % 25 === 0) { console.log(DOM, 'stars', stars || 'tous', 'page', p, '/', pages, 'avis', all.length); save(); }
    await sleep(350 + Math.random() * 450);
  }
  save();
  if (stars === '' && !Object.keys(extra).length && all.length >= (n || 0) * 0.95) break; // tout pris sans filtre
}
save(); console.log(DOM, 'FINI', all.length, '/', n, '->', out);
await b.close();
