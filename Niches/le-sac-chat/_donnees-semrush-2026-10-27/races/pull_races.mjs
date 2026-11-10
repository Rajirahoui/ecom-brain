// Tire, pour chaque race, les mots-clés SEMrush (base FR, requête large) qui contiennent « sac » :
// filtre « inclure » de Keyword Magic, correspondance partielle (operation 7 : prend aussi « sacs », « sacoche »).
// Raji (2026-10-27) : le mot-clé doit contenir « sac », c'est une boutique de niche.
import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const path = require('node:path');
const HERE = path.dirname(require('node:url').fileURLToPath(import.meta.url));
const MOTS = ['sac'];
const PHRASE = MOTS.map(value => ({inverted: false, operation: 7, value}));
const SEEDS = process.argv.slice(2);
const slug = s => s.normalize('NFKD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-');
const browser = await chromium.connectOverCDP('http://127.0.0.1:9225');
const page = browser.contexts()[0].pages().find(p => p.url().includes('semrush.com/analytics/keywordmagic/?q=carrelage'));
if (!page) { console.log('page SEMrush introuvable'); process.exit(1); }
for (const SEED of SEEDS) {
  const out = path.join(HERE, slug(SEED) + '.json');
  if (fs.existsSync(out)) { console.log(SEED, 'déjà tiré'); continue; }
  const all = [];
  let stop = false;
  for (let n = 1; all.length < 10000; n++) {
    const body = {id: 100+n, jsonrpc: '2.0', method: 'ideas.GetKeywords', params: {mode: 0, currency: 'USD', database: 'fr',
      filter: {phrase: PHRASE, competition_level: [], cpc: [], difficulty: [], results: [], serp_features: [{inverted: false, value: []}], volume: [], words_count: [], phrase_include_logic: 0},
      groups: [], order: {direction: 1, field: 'volume'}, groups_order: {direction: 1, field: 'relevance'}, phrase: SEED,
      questions_only: false, topics_enabled: true, page: {number: n, size: 100}}};
    const res = await page.evaluate(async b => {
      const r = await fetch('/kmtgw/v2/webapi', {method: 'POST', credentials: 'include', headers: {'content-type': 'application/json'}, body: JSON.stringify(b)});
      return {status: r.status, text: await r.text()};
    }, body);
    let j; try { j = JSON.parse(res.text); } catch { console.log(SEED, 'non-JSON', res.status, res.text.slice(0, 300)); stop = true; break; }
    if (j.error) { console.log(SEED, 'erreur page', n, JSON.stringify(j.error).slice(0, 300)); stop = true; break; }
    const kws = j.result.keywords || [];
    all.push(...kws.map(k => ({phrase: k.phrase, volume: k.volume, cpc: k.cpc, kd: k.difficulty, intents: k.intents, comp: k.competition_level, results: k.results, trend: k.trend})));
    if (kws.length < 100) break;
    await page.waitForTimeout(1500);
  }
  if (stop && all.length === 0) process.exit(2);
  if (all.length === 0) { console.log(SEED, 'vide'); continue; }
  fs.writeFileSync(out, JSON.stringify(all));
  console.log(SEED, all.length, all.length >= 10000 ? 'PLAFOND' : '', stop ? 'INCOMPLET' : '');
  await page.waitForTimeout(1500);
}
process.exit(0);
