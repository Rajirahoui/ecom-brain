// SEMrush US, un seul flux sur 9230 : résumé niche + SERP naturelle + métriques des pages.
// usage: node sr.mjs phrases.txt out.json   (SR_DB=us)
import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const DB = process.env.SR_DB || 'us';
const phrases = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n').map(s => s.trim()).filter(Boolean);
const OUT = process.argv[3];
const done = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : {};
const sleep = ms => new Promise(r => setTimeout(r, ms));
const browser = await chromium.connectOverCDP('http://127.0.0.1:9230');
const page = await browser.contexts()[0].newPage();
await page.goto('https://www.semrush.com/analytics/keywordoverview/?db=' + DB, {waitUntil: 'domcontentloaded', timeout: 60000});
await page.waitForTimeout(5000);
const call = async (path, method, params) => { const r = await page.evaluate(async ({path, method, params}) => {
  const r = await fetch(path, {method: 'POST', credentials: 'include', headers: {'content-type': 'application/json'}, body: JSON.stringify({id: 1, jsonrpc: '2.0', method, params})});
  try { return await r.json(); } catch { return {error: {message: 'non-JSON ' + r.status}}; }
}, {path, method, params}); await sleep(4000); return r; };
const info = await call('/kwogw/v2/webapi', 'user.GetInfo', {});
console.log('user', JSON.stringify(info).slice(0, 200));
let n = 0;
for (const phrase of phrases) {
  if (done[phrase]) continue;
  const base = {phrase, device: 0, currency: 'USD', database: DB, location: 0, date: ''};
  const sum = await call('/kwogw/v2/webapi', 'ideas.GetKeywordsSummary', {...base, mode: 0, questions_only: false});
  if (sum.error && /limit/i.test(JSON.stringify(sum.error))) { console.log('STOP limite'); break; }
  const s = await call('/kwogw/v2/webapi', 'serp.GetURLs', base);
  if (s.error) { console.log('err', phrase, JSON.stringify(s.error).slice(0, 200)); if (/limit/i.test(JSON.stringify(s.error))) { console.log('STOP limite'); break; } continue; }
  const org = [], seen = new Set();
  for (const x of s.result || []) if (x.kind === null && !seen.has(x.url)) { seen.add(x.url); org.push(x); }
  const feats = [...new Set((s.result || []).filter(x => x.kind !== null).map(x => x.kind))];
  const urls = org.slice(0, 10).map(x => x.url);
  const om = urls.length ? await call('/kwogw/v2/webapi', 'serp.GetURLsOrganicMetrics', {...base, urls}) : {result: []};
  const bm = urls.length ? await call('/kwogw/v2/webapi', 'serp.GetURLsBacklinksMetrics', {...base, urls}) : {result: []};
  const O = Object.fromEntries((om.result || []).map(x => [x.url, x]));
  const B = Object.fromEntries((bm.result || []).map(x => [x.url, x]));
  done[phrase] = {sum: sum.result || null, feats, org: org.slice(0, 10).map(x => ({pos: x.position, d: (x.domain || '').replace(/^www\./, ''), u: x.url, tr: O[x.url]?.traffic, kw: O[x.url]?.keywords_count, rd: B[x.url]?.domains_count, bl: B[x.url]?.backlinks_count, as: B[x.url]?.authority_score}))};
  fs.writeFileSync(OUT, JSON.stringify(done));
  n++; console.log(new Date().toTimeString().slice(0, 8), n, phrase, 'total', sum.result?.total_volume);
}
console.log('FINI', n);
await page.close(); process.exit(0);
