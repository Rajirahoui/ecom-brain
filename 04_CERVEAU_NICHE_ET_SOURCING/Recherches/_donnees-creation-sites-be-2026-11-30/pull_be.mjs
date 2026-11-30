// usage: node pull_be.mjs seeds.txt out.json maxPages
// One stream: SEMrush Keyword Magic (broad match, db=be) through the Playwright-extension relay on 127.0.0.1:8768.
import fs from 'node:fs';
const [,, SEEDS, OUT, MAXP = '20'] = process.argv;
const seeds = fs.readFileSync(SEEDS, 'utf8').split('\n').map(s => s.trim()).filter(s => s && !s.startsWith('#'));
const done = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : {};
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function evalJs(fn) {
  const r = await fetch('http://127.0.0.1:8768', { method: 'POST', body: JSON.stringify({ name: 'browser_evaluate', arguments: { function: fn } }) });
  const j = await r.json();
  const t = j.result?.content?.[0]?.text || JSON.stringify(j).slice(0, 300);
  const m = t.match(/### Result\n([\s\S]*?)\n###/);
  if (!m) throw new Error('no result: ' + t.slice(0, 300));
  return JSON.parse(JSON.parse(m[1]));
}
function fnFor(seed, page) {
  const body = { id: 900, jsonrpc: '2.0', method: 'ideas.GetKeywords', params: { mode: 0, currency: 'USD', database: 'be',
    filter: { phrase: [], competition_level: [], cpc: [], difficulty: [], results: [], serp_features: [{ inverted: false, value: [] }], volume: [], words_count: [], phrase_include_logic: 0 },
    groups: [], order: { direction: 1, field: 'volume' }, groups_order: { direction: 1, field: 'relevance' }, phrase: seed,
    questions_only: false, topics_enabled: false, page: { number: page, size: 100 } } };
  return `async () => { const r = await fetch('/kmtgw/v2/webapi', {method:'POST', credentials:'include', headers:{'content-type':'application/json'}, body: ${JSON.stringify(JSON.stringify(body))}}); const t = await r.text(); try { const j = JSON.parse(t); if (j.error) return JSON.stringify({error: j.error}); return JSON.stringify({rows: (j.result.keywords||[]).map(k => ({p:k.phrase, v:k.volume, kd:k.difficulty, cpc:k.cpc, in:k.intents, tr:k.trend}))}); } catch(e) { return JSON.stringify({error: {message: 'non-JSON ' + r.status + ' ' + t.slice(0,150)}}); } }`;
}
async function reopen() {
  try {
    const r = await fetch('http://127.0.0.1:8768', { method: 'POST', body: JSON.stringify({ name: 'browser_navigate', arguments: { url: 'https://www.semrush.com/analytics/keywordmagic/?db=be&q=creation%20site%20internet' } }) });
    const j = await r.json(); console.log('reopen', (j.result?.content?.[0]?.text || '').match(/Page URL: \S+/)?.[0] || 'échec');
  } catch (e) { console.log('reopen-err', String(e).slice(0, 120)); }
  await sleep(6000);
}
let calls = 0;
await reopen();
for (const seed of seeds) {
  if (done[seed]) continue;
  const rows = [];
  let page = 1, fails = 0, ok = true;
  while (page <= +MAXP) {
    let res;
    try { res = await evalJs(fnFor(seed, page)); }
    catch (e) { console.log('relay-err', seed, page, String(e).slice(0, 200)); fails++; if (fails > 4) { ok = false; break; } await sleep(10000); await reopen(); continue; }
    calls++;
    if (res.error) {
      const msg = JSON.stringify(res.error); console.log('error', seed, page, msg.slice(0, 200));
      if (/limit/i.test(msg)) { console.log('STOP limite', calls); fs.writeFileSync(OUT, JSON.stringify(done)); process.exit(3); }
      fails++; if (fails > 3) { ok = false; break; } await sleep(30000); continue;
    }
    rows.push(...res.rows);
    if (res.rows.length < 100) break;
    page++; await sleep(4000);
  }
  if (ok) { done[seed] = rows; fs.writeFileSync(OUT, JSON.stringify(done)); }
  console.log(new Date().toISOString().slice(11, 19), seed, '→', rows.length, 'lignes,', page, 'pages, appels', calls);
  await sleep(4000);
}
console.log('FINI appels', calls);
