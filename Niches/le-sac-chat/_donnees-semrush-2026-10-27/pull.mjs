// Tire tous les mots-clés SEMrush (Keyword Magic, base FR, requête large) pour chaque graine,
// jusqu'aux mots à 0 recherche. Un JSON par graine. Une graine déjà tirée est sautée.
import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const path = require('node:path');
const HERE = path.dirname(require('node:url').fileURLToPath(import.meta.url));
const SEEDS = process.argv.slice(2);
const MAXROWS = 10000;
const slug = s => s.normalize('NFKD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-');
const browser = await chromium.connectOverCDP('http://127.0.0.1:9225');
const page = browser.contexts()[0].pages().find(p => p.url().includes('semrush.com/analytics/keywordmagic/?q=carrelage'));
if (!page) { console.log('page SEMrush introuvable'); process.exit(1); }
for (const SEED of SEEDS) {
  const out = path.join(HERE, slug(SEED) + '.json');
  if (fs.existsSync(out)) { console.log(SEED, 'déjà tiré'); continue; }
  const all = [];
  let stop = false;
  for (let n = 1; all.length < MAXROWS; n++) {
    const body = {id: 100+n, jsonrpc: '2.0', method: 'ideas.GetKeywords', params: {mode: 0, currency: 'USD', database: 'fr',
      filter: {phrase: [], competition_level: [], cpc: [], difficulty: [], results: [], serp_features: [{inverted: false, value: []}], volume: [], words_count: [], phrase_include_logic: 0},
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
  // SEMrush ne développe une graine que si elle existe elle-même comme mot-clé : sinon, réponse vide.
  if (all.length === 0) { console.log(SEED, 'absente de SEMrush (personne ne tape cette forme) : prendre une forme réelle'); continue; }
  fs.writeFileSync(out, JSON.stringify(all));
  console.log(SEED, all.length, all.length >= MAXROWS ? 'PLAFOND' : '', stop ? 'INCOMPLET' : '');
  await page.waitForTimeout(2000);
}
process.exit(0);
