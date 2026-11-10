// usage: node serp3.mjs phrases.txt out.json
import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const phrases = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n').filter(Boolean);
const OUT = process.argv[3];
const done = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : {};
const sleep = ms => new Promise(r => setTimeout(r, ms));
const browser = await chromium.connectOverCDP('http://127.0.0.1:9230');
const page = await browser.contexts()[0].newPage();
await page.goto('https://www.semrush.com/analytics/keywordoverview/?db=fr', {waitUntil: 'domcontentloaded'});
await page.waitForTimeout(4000);
const call = (method, params) => page.evaluate(async ({method, params}) => {
  const r = await fetch('/kwogw/v2/webapi', {method: 'POST', credentials: 'include', headers: {'content-type': 'application/json'}, body: JSON.stringify({id: 1, jsonrpc: '2.0', method, params})});
  try { return await r.json(); } catch { return {error: {message: 'non-JSON ' + r.status}}; }
}, {method, params});
let errs = 0, n = 0;
for (const phrase of phrases) {
  if (done[phrase]) continue;
  try {
    const base = {phrase, device: 0, currency: 'USD', database: 'fr', location: 0, date: ''};
    const sum = await call('ideas.GetKeywordsSummary', {...base, mode: 0, questions_only: false});
    const s = await call('serp.GetURLs', base);
    if (s.error) { console.log('err', phrase, JSON.stringify(s.error).slice(0, 200)); errs++; if (errs > 5) { console.log('STOP'); break; } await sleep(60000); continue; }
    errs = 0;
    const org = []; const seen = new Set();
    for (const x of s.result || []) { if (x.kind === null && !seen.has(x.url)) { seen.add(x.url); org.push(x); } }
    const urls = org.slice(0, 10).map(x => x.url);
    const om = urls.length ? await call('serp.GetURLsOrganicMetrics', {...base, urls}) : {result: []};
    const bm = urls.length ? await call('serp.GetURLsBacklinksMetrics', {...base, urls}) : {result: []};
    const O = Object.fromEntries((om.result || []).map(x => [x.url, x]));
    const B = Object.fromEntries((bm.result || []).map(x => [x.url, x]));
    done[phrase] = {sum: sum.result || null, org: org.slice(0, 10).map(x => ({pos: x.position, d: x.domain, u: x.url, tr: O[x.url]?.traffic, kw: O[x.url]?.keywords_count, rd: B[x.url]?.domains_count, as: B[x.url]?.authority_score}))};
    fs.writeFileSync(OUT, JSON.stringify(done));
    n++; if (n % 10 === 0) console.log(new Date().toISOString().slice(11, 19), 'serp', n, phrase);
  } catch (e) { console.log('exc', phrase, String(e).slice(0, 150)); await sleep(30000); }
  await sleep(2000);
}
console.log('FINI serp', n);
try { await page.close(); } catch {}
process.exit(0);
