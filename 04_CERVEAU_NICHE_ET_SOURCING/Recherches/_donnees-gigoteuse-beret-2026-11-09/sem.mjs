// SEMrush FR, un seul flux sur 9230 : info compte, puis pour chaque graine : résumé (volume total), overview du mot, Keyword Magic 500 mots.
import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const seeds = process.argv.slice(3); const OUT = process.argv[2]; const DB = 'fr';
const sleep = ms => new Promise(r => setTimeout(r, ms));
const browser = await chromium.connectOverCDP('http://127.0.0.1:' + (process.env.SR_PORT || '9230') + '');
const ctx = browser.contexts()[0];
const page = await ctx.newPage();
await page.setExtraHTTPHeaders({});
await page.goto('https://www.semrush.com/analytics/keywordoverview/?db=fr', {waitUntil: 'domcontentloaded', timeout: 60000});
await page.waitForTimeout(6000);
const call = async (path, method, params) => { const r = await page.evaluate(async ({path, method, params}) => {
  const r = await fetch(path, {method: 'POST', credentials: 'include', headers: {'content-type': 'application/json'}, body: JSON.stringify({id: 1, jsonrpc: '2.0', method, params})});
  try { return await r.json(); } catch { return {error: {message: 'non-JSON ' + r.status}}; }
}, {path, method, params}); await sleep(4000); return r; };
const info = await call('/kwogw/v2/webapi', 'user.GetInfo', {});
console.log('user', JSON.stringify(info).slice(0, 300));
if (info.error) { await page.close(); process.exit(1); }
const out = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : {};
const F = {phrase: [], competition_level: [], results: [], serp_features: [{inverted: false, value: []}], words_count: [], phrase_include_logic: 0, difficulty: [], volume: [], cpc: []};
for (const q of seeds) {
  if (out[q]) continue;
  const base = {phrase: q, device: 0, currency: 'EUR', database: DB, location: 0, date: ''};
  const sum = await call('/kwogw/v2/webapi', 'ideas.GetKeywordsSummary', {...base, mode: 0, questions_only: false});
  console.log(q, 'summary', JSON.stringify(sum).slice(0, 200));
  const rows = [];
  for (let p = 1; p <= 5; p++) {
    const j = await call('/kmtgw/v2/webapi', 'ideas.GetKeywords', {mode: 0, currency: 'EUR', database: DB, filter: F, groups: [], order: {direction: 1, field: 'volume'}, groups_order: {direction: 1, field: 'relevance'}, phrase: q, questions_only: false, topics_enabled: false, page: {number: p, size: 100}});
    if (j.error) { console.log('error', JSON.stringify(j.error).slice(0, 200)); break; }
    const k = j.result.keywords || [];
    for (const x of k) rows.push({p: x.phrase, v: x.volume, kd: x.difficulty, cpc: x.cpc, in: x.intents, tr: x.trend});
    console.log(q, 'page', p, rows.length);
    if (k.length < 100) break;
  }
  out[q] = {sum: sum.result || sum.error, rows};
  fs.writeFileSync(OUT, JSON.stringify(out));
}
await page.close(); process.exit(0);
