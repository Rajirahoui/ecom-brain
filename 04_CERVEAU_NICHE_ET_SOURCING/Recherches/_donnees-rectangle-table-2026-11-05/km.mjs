// Keyword Magic (requête large) sur 9232 : 500 premiers mots par volume, avec CPC, intention, tendance.
import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const [,, Q, OUT] = process.argv; const DB = process.env.SR_DB || 'us';
const browser = await chromium.connectOverCDP('http://127.0.0.1:' + (process.env.SR_PORT || '9232'));
const page = await browser.contexts()[0].newPage();
await page.goto('https://www.semrush.com/analytics/keywordmagic/?db=' + DB, {waitUntil: 'domcontentloaded', timeout: 60000});
await page.waitForTimeout(5000);
const F = {phrase: [], competition_level: [], results: [], serp_features: [{inverted: false, value: []}], words_count: [], phrase_include_logic: 0, difficulty: [], volume: [], cpc: []};
const rows = [];
for (let p = 1; p <= 5; p++) {
  const j = await page.evaluate(async b => (await fetch('/kmtgw/v2/webapi', {method: 'POST', credentials: 'include', headers: {'content-type': 'application/json'}, body: JSON.stringify(b)})).json(),
    {id: 905, jsonrpc: '2.0', method: 'ideas.GetKeywords', params: {mode: 0, currency: 'USD', database: DB, filter: F, groups: [], order: {direction: 1, field: 'volume'}, groups_order: {direction: 1, field: 'relevance'}, phrase: Q, questions_only: false, topics_enabled: false, page: {number: p, size: 100}}});
  if (j.error) { console.log('error', JSON.stringify(j.error).slice(0, 200)); break; }
  for (const x of j.result.keywords || []) rows.push({p: x.phrase, v: x.volume, kd: x.difficulty, cpc: x.cpc, in: x.intents, tr: x.trend});
  console.log('page', p, rows.length);
  await page.waitForTimeout(4000);
}
fs.writeFileSync(OUT, JSON.stringify(rows));
await page.close(); process.exit(0);
