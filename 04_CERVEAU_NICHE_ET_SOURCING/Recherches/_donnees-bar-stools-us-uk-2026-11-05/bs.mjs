// Bar stools US vs UK, un seul flux sur 9232 (compte 2) : Keyword Magic large + résumé niche + SERP naturelle + totaux des variantes qui passent la méthode.
// usage: node bs.mjs out.json
import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const OUT = process.argv[2];
const PORT = process.env.SR_PORT || '9232';
const done = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : {};
const save = () => fs.writeFileSync(OUT, JSON.stringify(done));
const sleep = ms => new Promise(r => setTimeout(r, ms));
const SEEDS = ['bar stool', 'counter stool'];
const PHRASES = ['bar stools', 'counter stools', 'breakfast bar stools', 'kitchen bar stools', 'swivel bar stools'];
const browser = await chromium.connectOverCDP('http://127.0.0.1:' + PORT);
const page = await browser.contexts()[0].newPage();
await page.goto('https://www.semrush.com/analytics/keywordoverview/?db=us', {waitUntil: 'domcontentloaded', timeout: 60000});
await page.waitForTimeout(5000);
console.log('url', page.url());
const call = async (path, method, params) => { const r = await page.evaluate(async ({path, method, params}) => {
  const r = await fetch(path, {method: 'POST', credentials: 'include', headers: {'content-type': 'application/json'}, body: JSON.stringify({id: 1, jsonrpc: '2.0', method, params})});
  try { return await r.json(); } catch { return {error: {message: 'non-JSON ' + r.status}}; }
}, {path, method, params}); await sleep(4000); return r; };
const limit = r => r.error && /limit/i.test(JSON.stringify(r.error));
const F = {phrase: [], competition_level: [], results: [], serp_features: [{inverted: false, value: []}], words_count: [], phrase_include_logic: 0, difficulty: [], volume: [], cpc: []};
const BRANDS = /ikea|wayfair|amazon|walmart|target|dunelm|argos|john lewis|b&q|costco|homegoods|home depot|lowes|ashley|pottery barn|west elm|cb2|crate|rh |restoration|habitat|wilko|next |matalan|tesco|asda|the range|homebase|aldi|lidl|sam'?s|kohls|overstock|hobby lobby|big lots|at home|world market|joss|ebay|facebook|craigslist|marketplace|gumtree|frontgate|ballard|serena|article|amazon|lulu|arhaus|bassett|hooker|signature design|winsome|flash furniture|boraam|hillsdale|christopher knight|nathan james|safavieh|kirklands|marshalls|tj maxx|sams/i;
outer: for (const DB of ['us', 'uk']) {
  done[DB] ??= {km: {}, sr: {}, tot: {}};
  for (const seed of SEEDS) {
    if (done[DB].km[seed]) continue;
    const rows = [];
    for (let p = 1; p <= 3; p++) {
      const j = await call('/kmtgw/v2/webapi', 'ideas.GetKeywords', {mode: 0, currency: 'USD', database: DB, filter: F, groups: [], order: {direction: 1, field: 'volume'}, groups_order: {direction: 1, field: 'relevance'}, phrase: seed, questions_only: false, topics_enabled: false, page: {number: p, size: 100}});
      if (limit(j)) { console.log('STOP limite', JSON.stringify(j.error)); break outer; }
      if (j.error) { console.log('err km', DB, seed, JSON.stringify(j.error).slice(0, 200)); break; }
      const ks = j.result.keywords || [];
      for (const x of ks) rows.push({p: x.phrase, v: x.volume, kd: x.difficulty, cpc: x.cpc, in: x.intents, tr: x.trend});
      console.log(new Date().toTimeString().slice(0, 8), DB, 'km', seed, 'page', p, rows.length);
      if (ks.length < 100) break;
    }
    done[DB].km[seed] = rows; save();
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
  // Variantes qui passent la méthode : volume 1 001-10 000, KD <= 29, pas de marque, pas de service ni de pièce détachée (intention ignorée : codes API peu fiables ici).
  const all = new Map();
  for (const rows of Object.values(done[DB].km)) for (const r of rows) all.set(r.p, r);
  const cands = [...all.values()].filter(r => r.v > 1000 && r.v <= 10000 && r.kd != null && r.kd <= 29 && !/near me|for sale|used|repair|cushion|cover|replacement|parts|diy/i.test(r.p) && !BRANDS.test(r.p)).sort((a, b) => b.v - a.v).slice(0, 15);
  for (const c of cands) {
    if (done[DB].tot[c.p]) continue;
    const sum = await call('/kwogw/v2/webapi', 'ideas.GetKeywordsSummary', {phrase: c.p.replace(/\b(and|for|with|of|the|a|to)\b/g, ' ').replace(/\s+/g, ' ').trim(), device: 0, currency: 'USD', database: DB, location: 0, date: '', mode: 0, questions_only: false});
    if (limit(sum)) { console.log('STOP limite'); break outer; }
    done[DB].tot[c.p] = sum.result || {err: sum.error};
    save(); console.log(new Date().toTimeString().slice(0, 8), DB, 'tot', c.p, c.v, c.kd, sum.result?.total_volume);
  }
}
console.log('FINI');
await page.close(); process.exit(0);
