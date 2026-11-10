// Appliques murales US vs UK, un seul flux sur 9230 : Keyword Magic (tête de niche) + résumé niche + SERP naturelle.
// usage: node cmp.mjs out.json
import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const OUT = process.argv[2];
const done = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : {};
const save = () => fs.writeFileSync(OUT, JSON.stringify(done));
const sleep = ms => new Promise(r => setTimeout(r, ms));
const SEEDS = ['wall sconce', 'wall light', 'wall lamp'];
const PHRASES = ['wall sconces', 'wall lights', 'wall lamp', 'plug in wall sconce', 'bedroom wall lights'];
const browser = await chromium.connectOverCDP('http://127.0.0.1:9230');
const page = await browser.contexts()[0].newPage();
await page.goto('https://www.semrush.com/analytics/keywordoverview/?db=us', {waitUntil: 'domcontentloaded', timeout: 60000});
await page.waitForTimeout(5000);
const call = async (path, method, params) => { const r = await page.evaluate(async ({path, method, params}) => {
  const r = await fetch(path, {method: 'POST', credentials: 'include', headers: {'content-type': 'application/json'}, body: JSON.stringify({id: 1, jsonrpc: '2.0', method, params})});
  try { return await r.json(); } catch { return {error: {message: 'non-JSON ' + r.status}}; }
}, {path, method, params}); await sleep(4000); return r; };
const limit = r => r.error && /limit/i.test(JSON.stringify(r.error));
const F = {phrase: [], competition_level: [], results: [], serp_features: [{inverted: false, value: []}], words_count: [], phrase_include_logic: 0, difficulty: [], volume: [], cpc: []};
outer: for (const DB of ['us', 'uk']) {
  done[DB] ??= {km: {}, sr: {}};
  for (const seed of SEEDS) {
    if (done[DB].km[seed]) continue;
    const j = await call('/kmtgw/v2/webapi', 'ideas.GetKeywords', {mode: 0, currency: 'USD', database: DB, filter: F, groups: [], order: {direction: 1, field: 'volume'}, groups_order: {direction: 1, field: 'relevance'}, phrase: seed, questions_only: false, topics_enabled: false, page: {number: 1, size: 100}});
    if (limit(j)) { console.log('STOP limite'); break outer; }
    if (j.error) { console.log('err km', DB, seed, JSON.stringify(j.error).slice(0, 200)); continue; }
    done[DB].km[seed] = (j.result.keywords || []).map(x => ({p: x.phrase, v: x.volume, kd: x.difficulty, in: x.intents, tr: x.trend}));
    save(); console.log(new Date().toTimeString().slice(0, 8), DB, 'km', seed, done[DB].km[seed].length);
  }
  for (const phrase of PHRASES) {
    if (done[DB].sr[phrase]) continue;
    const base = {phrase, device: 0, currency: 'USD', database: DB, location: 0, date: ''};
    const sum = await call('/kwogw/v2/webapi', 'ideas.GetKeywordsSummary', {...base, mode: 0, questions_only: false});
    if (limit(sum)) { console.log('STOP limite'); break outer; }
    const s = await call('/kwogw/v2/webapi', 'serp.GetURLs', base);
    if (limit(s)) { console.log('STOP limite'); break outer; }
    const org = [], seen = new Set();
    for (const x of s.result || []) if (x.kind === null && !seen.has(x.url)) { seen.add(x.url); org.push(x); }
    const feats = [...new Set((s.result || []).filter(x => x.kind !== null).map(x => x.kind))];
    const urls = org.slice(0, 10).map(x => x.url);
    const om = urls.length ? await call('/kwogw/v2/webapi', 'serp.GetURLsOrganicMetrics', {...base, urls}) : {result: []};
    const bm = urls.length ? await call('/kwogw/v2/webapi', 'serp.GetURLsBacklinksMetrics', {...base, urls}) : {result: []};
    const O = Object.fromEntries((om.result || []).map(x => [x.url, x]));
    const B = Object.fromEntries((bm.result || []).map(x => [x.url, x]));
    done[DB].sr[phrase] = {sum: sum.result || null, sumErr: sum.error || null, feats, org: org.slice(0, 10).map(x => ({pos: x.position, d: (x.domain || '').replace(/^www\./, ''), u: x.url, tr: O[x.url]?.traffic, kw: O[x.url]?.keywords_count, rd: B[x.url]?.domains_count, as: B[x.url]?.authority_score}))};
    save(); console.log(new Date().toTimeString().slice(0, 8), DB, 'sr', phrase, 'total', sum.result?.total_volume, 'org', org.length);
  }
}
console.log('FINI');
await page.close(); process.exit(0);
