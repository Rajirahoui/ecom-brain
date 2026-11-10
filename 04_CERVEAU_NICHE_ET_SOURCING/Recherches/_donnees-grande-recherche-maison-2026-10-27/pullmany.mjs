import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const seeds = fs.readFileSync('seeds.tsv', 'utf8').trim().split('\n').map(l => l.split('\t')[0]);
const OUT = 'raw.json';
const done = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : {};
const browser = await chromium.connectOverCDP('http://127.0.0.1:9225');
const page = browser.contexts()[0].pages().find(p => p.url().includes('semrush.com/analytics/keywordmagic'));
if (!page) { console.log('page SEMrush introuvable'); process.exit(1); }
let i = 0; let errs = 0;
for (const seed of seeds) {
  i++;
  if (done[seed]) continue;
  const body = {id: 500 + i, jsonrpc: '2.0', method: 'ideas.GetKeywords', params: {mode: 0, currency: 'USD', database: 'fr',
    filter: {phrase: [], competition_level: [], cpc: [], difficulty: [], results: [], serp_features: [{inverted: false, value: []}], volume: [], words_count: [], phrase_include_logic: 0},
    groups: [], order: {direction: 1, field: 'volume'}, groups_order: {direction: 1, field: 'relevance'}, phrase: seed,
    questions_only: false, topics_enabled: false, page: {number: 1, size: 100}}};
  const res = await page.evaluate(async b => {
    const r = await fetch('/kmtgw/v2/webapi', {method: 'POST', credentials: 'include', headers: {'content-type': 'application/json'}, body: JSON.stringify(b)});
    return {status: r.status, text: await r.text()};
  }, body);
  let j; try { j = JSON.parse(res.text); } catch { console.log('non-JSON', seed, res.status, res.text.slice(0, 200)); break; }
  if (j.error) { console.log('error', seed, JSON.stringify(j.error).slice(0, 200)); errs++; if (errs >= 3) break; await page.waitForTimeout(8000); continue; }
  errs = 0;
  const kws = (j.result.keywords || []).map(k => ({phrase: k.phrase, volume: k.volume, cpc: k.cpc, kd: k.difficulty, intents: k.intents}));
  done[seed] = kws;
  fs.writeFileSync(OUT, JSON.stringify(done));
  console.log(i, seed, kws.length, kws[0]?.phrase, kws[0]?.volume);
  await page.waitForTimeout(1800);
}
console.log('FINI', Object.keys(done).length);
process.exit(0);
