// SPIKE (jetable) : une seule page Transparency (GB, Shopping), appels RPC par fetch, 6 s d'écart.
// usage: node transp_uk.mjs probe <domain> | suggest <out.json> <mots...> | check <out.json> <domaines...>
import { createRequire } from 'module';
import fs from 'fs';
const require = createRequire('/Users/redle/.claude/mcp-servers/playwright-google/node_modules/');
const { chromium } = require('playwright');
const [cmd, a1, ...rest] = process.argv.slice(2);
const GB = 2826;
const ymd = d => +d.toISOString().slice(0, 10).replace(/-/g, '');
const day = n => new Date(Date.now() - n * 864e5);
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const page = await (await browser.newContext({ locale: 'en-GB' })).newPage();
await page.goto('https://adstransparency.google.com/?region=GB&preset-date=Last+30+days&platform=SHOPPING', { waitUntil: 'domcontentloaded', timeout: 60000 });
await page.waitForTimeout(6000);
const rpc = (svc, req) => page.evaluate(async ([svc, req]) => {
  const r = await fetch(`/anji/_/rpc/${svc}?authuser=0`, { method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' }, body: 'f.req=' + encodeURIComponent(JSON.stringify(req)) });
  return { status: r.status, text: await r.text() };
}, [svc, req]);
const wait = () => page.waitForTimeout(6000);
const creatives = async (domain, from, to) => {
  const r = await rpc('SearchService/SearchCreatives', { "2": 40, "3": { "6": ymd(from), "7": ymd(to), "8": [GB], "12": { "1": domain, "2": true }, "14": [4] }, "7": { "1": 1, "2": 0, "3": GB } });
  if (r.status !== 200) return { status: r.status };
  const j = JSON.parse(r.text); return { status: 200, total: +(j['5'] || (j['1'] || []).length), list: j['1'] || [] };
};
try {
  if (cmd === 'probe') {
    const r = await creatives(a1, day(30), day(0));
    console.log('status', r.status, 'total', r.total);
    console.log(JSON.stringify((r.list || []).slice(0, 2), null, 1).slice(0, 4000));
  } else if (cmd === 'suggest') {
    const res = fs.existsSync(a1) ? JSON.parse(fs.readFileSync(a1)) : {};
    for (const w of rest) {
      if (res[w]) continue;
      const s = await rpc('SearchService/SearchSuggestions', { "1": w, "2": +(process.env.N || 10), "3": +(process.env.N || 10) });
      if (s.status !== 200) { console.log('HTTP', s.status, 'stop'); break; }
      const sj = JSON.parse(s.text)['1'] || [];
      res[w] = { doms: sj.filter(x => x['2']).map(x => x['2']['1']), advs: sj.filter(x => x['1']).map(x => x['1']['1']) };
      fs.writeFileSync(a1, JSON.stringify(res, null, 1));
      console.log(w, '->', res[w].doms.join(', '), '| adv:', res[w].advs.slice(0, 4).join(' / '));
      await wait();
    }
  } else if (cmd === 'check') {
    const res = fs.existsSync(a1) ? JSON.parse(fs.readFileSync(a1)) : {};
    for (const d of rest) {
      if (res[d]) continue;
      const now = await creatives(d, day(30), day(0));
      if (now.status !== 200) { console.log('HTTP', now.status, 'stop'); break; }
      await wait();
      const firsts = now.list.map(c => c['6']?.['1']).filter(Boolean).map(Number);
      const lasts = now.list.map(c => c['7']?.['1']).filter(Boolean).map(Number);
      const age = firsts.length ? Math.round((Date.now() / 1000 - Math.min(...firsts)) / 86400) : null;
      res[d] = { actifs30j: now.total, ageJours: age, passe: age !== null && age >= 90, adv: [...new Set(now.list.map(c => c['12']))],
        plusAncienneDiffusion: firsts.length ? new Date(Math.min(...firsts) * 1000).toISOString().slice(0, 10) : null,
        derniereDiffusion: lasts.length ? new Date(Math.max(...lasts) * 1000).toISOString().slice(0, 10) : null };
      fs.writeFileSync(a1, JSON.stringify(res, null, 1));
      console.log(d, JSON.stringify(res[d]));
    }
  }
} finally { await browser.close(); }
