// Keyword Magic requête large, 5 pages de 100 par graine, un seul flux sur 9230.
// usage: node km5.mjs out.json
import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const OUT = process.argv[2];
const done = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : {};
const JOBS = [['us', 'wall sconce'], ['us', 'sconce'], ['uk', 'wall light']];
const browser = await chromium.connectOverCDP('http://127.0.0.1:9230');
const page = await browser.contexts()[0].newPage();
await page.goto('https://www.semrush.com/analytics/keywordmagic/?db=us', {waitUntil: 'domcontentloaded', timeout: 60000});
await page.waitForTimeout(5000);
const F = {phrase: [], competition_level: [], results: [], serp_features: [{inverted: false, value: []}], words_count: [], phrase_include_logic: 0, difficulty: [], volume: [], cpc: []};
outer: for (const [DB, Q] of JOBS) {
  const key = DB + '|' + Q;
  if (done[key]) continue;
  const rows = [];
  for (let p = 1; p <= 5; p++) {
    const j = await page.evaluate(async b => (await fetch('/kmtgw/v2/webapi', {method: 'POST', credentials: 'include', headers: {'content-type': 'application/json'}, body: JSON.stringify(b)})).json(),
      {id: 905, jsonrpc: '2.0', method: 'ideas.GetKeywords', params: {mode: 0, currency: 'USD', database: DB, filter: F, groups: [], order: {direction: 1, field: 'volume'}, groups_order: {direction: 1, field: 'relevance'}, phrase: Q, questions_only: false, topics_enabled: false, page: {number: p, size: 100}}});
    await page.waitForTimeout(4000);
    if (j.error) { console.log('error', key, JSON.stringify(j.error).slice(0, 200)); if (/limit/i.test(JSON.stringify(j.error))) break outer; break; }
    const ks = j.result.keywords || [];
    for (const x of ks) rows.push({p: x.phrase, v: x.volume, kd: x.difficulty, in: x.intents, tr: x.trend});
    console.log(new Date().toTimeString().slice(0, 8), key, 'page', p, rows.length);
    if (ks.length < 100) break;
  }
  done[key] = rows;
  fs.writeFileSync(OUT, JSON.stringify(done));
}
console.log('FINI');
await page.close(); process.exit(0);
