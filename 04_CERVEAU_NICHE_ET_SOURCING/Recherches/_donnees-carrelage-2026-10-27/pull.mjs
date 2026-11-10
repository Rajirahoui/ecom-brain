import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const SEED = process.argv[2] || 'table basse';
const OUT = process.argv[3] || 'table-basse.json';
const MAXROWS = +(process.argv[4] || 3000);
const browser = await chromium.connectOverCDP('http://127.0.0.1:9225');
const page = browser.contexts()[0].pages().find(p => p.url().includes('keywordmagic/?q=carrelage'));
if (!page) { console.log('page SEMrush introuvable'); process.exit(1); }
const all = [];
for (let n = 1; all.length < MAXROWS; n++) {
  const body = {id: 100+n, jsonrpc: '2.0', method: 'ideas.GetKeywords', params: {mode: 0, currency: 'USD', database: 'fr',
    filter: {phrase: [], competition_level: [], cpc: [], difficulty: [], results: [], serp_features: [{inverted: false, value: []}], volume: [], words_count: [], phrase_include_logic: 0},
    groups: [], order: {direction: 1, field: 'volume'}, groups_order: {direction: 1, field: 'relevance'}, phrase: SEED,
    questions_only: false, topics_enabled: true, page: {number: n, size: 100}}};
  const res = await page.evaluate(async b => {
    const r = await fetch('/kmtgw/v2/webapi', {method: 'POST', credentials: 'include', headers: {'content-type': 'application/json'}, body: JSON.stringify(b)});
    return {status: r.status, text: await r.text()};
  }, body);
  let j; try { j = JSON.parse(res.text); } catch { console.log('non-JSON', res.status, res.text.slice(0, 300)); break; }
  if (j.error) { console.log('error page', n, JSON.stringify(j.error).slice(0, 300)); break; }
  const kws = j.result.keywords || [];
  all.push(...kws.map(k => ({phrase: k.phrase, volume: k.volume, cpc: k.cpc, kd: k.difficulty, intents: k.intents, comp: k.competition_level})));
  console.log('page', n, 'got', kws.length, 'last vol', kws.at(-1)?.volume);
  if (kws.length < 100) break;
  await page.waitForTimeout(1500);
}
fs.writeFileSync(OUT, JSON.stringify(all));
console.log('total', all.length);
process.exit(0);
