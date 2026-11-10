// usage: node pull3.mjs seeds.txt out.json workerIndex workerCount
import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const [,, SEEDS, OUT, WI, WN] = process.argv;
const all = fs.readFileSync(SEEDS, 'utf8').trim().split('\n').map(s => s.trim()).filter(Boolean);
const seeds = all.filter((_, i) => i % +WN === +WI);
const done = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : {};
const sleep = ms => new Promise(r => setTimeout(r, ms));
let browser, page;
async function connect() {
  browser = await chromium.connectOverCDP('http://127.0.0.1:9230');
  page = await browser.contexts()[0].newPage();
  await page.goto('https://www.semrush.com/analytics/keywordmagic/?db=fr', {waitUntil: 'domcontentloaded'});
  await page.waitForTimeout(4000);
}
await connect();
let limitWaits = 0, n = 0;
for (const seed of seeds) {
  if (done[seed]) continue;
  let tries = 0;
  while (true) {
    tries++;
    const body = {id: 900, jsonrpc: '2.0', method: 'ideas.GetKeywords', params: {mode: 0, currency: 'USD', database: 'fr',
      filter: {phrase: [], competition_level: [], cpc: [], difficulty: [], results: [], serp_features: [{inverted: false, value: []}], volume: [], words_count: [], phrase_include_logic: 0},
      groups: [], order: {direction: 1, field: 'volume'}, groups_order: {direction: 1, field: 'relevance'}, phrase: seed,
      questions_only: false, topics_enabled: false, page: {number: 1, size: 100}}};
    let res;
    try {
      res = await page.evaluate(async b => {
        const r = await fetch('/kmtgw/v2/webapi', {method: 'POST', credentials: 'include', headers: {'content-type': 'application/json'}, body: JSON.stringify(b)});
        return {status: r.status, text: await r.text()};
      }, body);
    } catch (e) {
      console.log('cdp-err', seed, String(e).slice(0, 150)); await sleep(30000);
      try { await connect(); } catch (e2) { console.log('reconnect-fail', String(e2).slice(0, 100)); }
      if (tries > 5) break; continue;
    }
    let j; try { j = JSON.parse(res.text); } catch { j = {error: {message: 'non-JSON ' + res.status + ' ' + res.text.slice(0, 120)}}; }
    if (j.error) {
      const msg = JSON.stringify(j.error);
      console.log('error', seed, msg.slice(0, 200));
      if (/limit/i.test(msg)) { limitWaits++; if (limitWaits > 4) { console.log('STOP limites'); process.exit(3); } await sleep(15 * 60000); continue; }
      if (tries > 4) break; await sleep(60000); continue;
    }
    done[seed] = (j.result.keywords || []).map(k => ({p: k.phrase, v: k.volume, cpc: k.cpc, kd: k.difficulty, in: k.intents, tr: k.trend}));
    fs.writeFileSync(OUT, JSON.stringify(done));
    n++; if (n % 25 === 0) console.log(new Date().toISOString().slice(11, 19), 'w' + WI, n, seed, done[seed].length);
    break;
  }
  await sleep(1500);
}
console.log('FINI w' + WI, n);
try { await page.close(); } catch {}
process.exit(0);
