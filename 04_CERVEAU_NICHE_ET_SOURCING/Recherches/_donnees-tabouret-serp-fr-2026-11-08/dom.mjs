// Métriques de domaine SEMrush (autorité, domaines référents, trafic), un seul flux sur 9230.
// usage: node dom.mjs <db> <domains.txt> <out.json>
import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const [,, DB, LIST, OUT] = process.argv;
const KEY = fs.readFileSync(new URL('./.dpa_key', import.meta.url), 'utf8').trim();
const doms = fs.readFileSync(LIST, 'utf8').split('\n').map(s => s.trim()).filter(Boolean);
const done = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : {};
const sleep = ms => new Promise(r => setTimeout(r, ms));
const browser = await chromium.connectOverCDP('http://127.0.0.1:9230');
const page = await browser.contexts()[0].newPage();
await page.goto('https://www.semrush.com/analytics/overview/?db=' + DB, {waitUntil: 'domcontentloaded', timeout: 60000});
await page.waitForTimeout(4000);
const rpc = async (method, args) => { const r = await page.evaluate(async b => { const r = await fetch('/dpa/rpc', {method: 'POST', credentials: 'include', headers: {'content-type': 'application/json'}, body: JSON.stringify(b)}); try { return await r.json(); } catch { return {error: {message: 'non-JSON ' + r.status}}; } },
  {id: 1, jsonrpc: '2.0', method, params: {request_id: crypto.randomUUID?.() || String(Date.now()), report: 'domain.overview', args, userId: 31404389, apiKey: KEY}}); await sleep(3500); return r; };
let n = 0;
for (const d of doms) {
  if (done[d]) continue;
  const o = await rpc('organic.Summary', {searchItem: d, searchType: 'domain', database: DB, dateFormat: 'date', dateType: 'daily'});
  if (o.error) { console.log('err', d, JSON.stringify(o.error).slice(0, 200)); if (/limit/i.test(JSON.stringify(o.error))) break; }
  const b = await rpc('backlinks.Summary', {searchItem: d, searchType: 'domain'});
  const rows = Array.isArray(o.result) ? o.result : [];
  const desk = rows.find(x => x.database === DB) || {}; const mob = rows.find(x => x.database === 'mobile-' + DB) || {};
  done[d] = {tr: (desk.organicTraffic || 0) + (mob.organicTraffic || 0), trD: desk.organicTraffic, trM: mob.organicTraffic, brand: (desk.organicTrafficBranded || 0) + (mob.organicTrafficBranded || 0), kw: desk.organicPositions, as: b.result?.authorityScore, rd: b.result?.referringDomains, bl: b.result?.backlinks};
  fs.writeFileSync(OUT, JSON.stringify(done));
  n++; console.log(new Date().toTimeString().slice(0, 8), n, d, JSON.stringify(done[d]));
}
console.log('FINI', n);
await page.close(); process.exit(0);
