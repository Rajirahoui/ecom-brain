// ONE adstransparency page for the whole run, filters France + last 30 days + Shopping; only the site changes.
import { createRequire } from 'module';
import fs from 'fs';
const require = createRequire('/Users/redle/.claude/mcp-servers/playwright-google/node_modules/');
const { chromium } = require('playwright');
const [out, ...items] = process.argv.slice(2);
const res = fs.existsSync(out) ? JSON.parse(fs.readFileSync(out)) : {};
const ymd = d => +d.toISOString().slice(0, 10).replace(/-/g, '');
const end = new Date(), start = new Date(Date.now() - 30 * 864e5);
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const page = await (await browser.newContext({ locale: 'fr-FR' })).newPage();
await page.goto('https://adstransparency.google.com/?region=FR&preset-date=Last+30+days&platform=SHOPPING', { waitUntil: 'domcontentloaded', timeout: 60000 }); await page.waitForTimeout(6000);
const rpc = (svc, req) => page.evaluate(async ([svc, req]) => {
  const r = await fetch(`/anji/_/rpc/${svc}?authuser=0`, { method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' }, body: 'f.req=' + encodeURIComponent(JSON.stringify(req)) });
  return { status: r.status, text: await r.text() };
}, [svc, req]);
const wait = () => page.waitForTimeout(6000);
try {
  for (const it of items) {
    if (res[it]) continue;
    let domain = it;
    if (!/^[a-z0-9-]+(\.[a-z0-9-]+)+$/i.test(it)) {
      const base = it.replace(/\s*[-–|]\s*(France|Belgique|BE|FR)$/i, '').replace(/\s+(FR|BE|France|Shop|Store|Official|Officiel)$/i, '').trim();
      const key = base.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g, '');
      let doms = [], advs = [], blocked = false;
      for (const q of [...new Set([base, key])]) {
        const s = await rpc('SearchService/SearchSuggestions', { "1": q, "2": 10, "3": 10 });
        if (s.status !== 200) { blocked = true; break; }
        const sj = JSON.parse(s.text)['1'] || [];
        doms = sj.filter(x => x['2']).map(x => x['2']['1']);
        advs = sj.filter(x => x['1']).map(x => x['1']['1']);
        await wait();
        const good = doms.filter(d => d.replace(/[^a-z0-9]/g, '').includes(key.slice(0, 8)));
        if (good.length) { const rank = d => /\.fr$/.test(d) ? 0 : /\.com$/.test(d) ? 1 : /\.(eu|shop|store|co)$/.test(d) ? 2 : 3; doms = good.sort((a, b) => rank(a) - rank(b)); break; }
        doms = [];
      }
      if (blocked) { console.log('HTTP bloqué, stop'); break; }
      if (!doms.length) { res[it] = { domain: null, advs }; fs.writeFileSync(out, JSON.stringify(res, null, 1)); console.log(it, '-> pas de domaine', advs.slice(0, 3).join(' / ')); continue; }
      domain = doms[0];
    }
    const r = await rpc('SearchService/SearchCreatives', { "2": 40, "3": { "6": ymd(start), "7": ymd(end), "8": [2250], "12": { "1": domain, "2": true }, "14": [4] }, "7": { "1": 1, "2": 0, "3": 2250 } });
    if (r.status !== 200) { console.log('HTTP', r.status, 'stop'); break; }
    const j = JSON.parse(r.text); const a = j['1'] || [];
    res[it] = { domain, actives: +(j['5'] || a.length), adv: [...new Set(a.map(c => c['12']))] };
    fs.writeFileSync(out, JSON.stringify(res, null, 1));
    console.log(it, '->', domain, '| actives 30j Shopping FR:', res[it].actives, '|', res[it].adv.join(', '));
    await wait();
  }
} finally { await browser.close(); }
