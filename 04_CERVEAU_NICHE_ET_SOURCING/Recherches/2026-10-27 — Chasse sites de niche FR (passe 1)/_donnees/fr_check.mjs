// Méthode de Raji : Transparency, France, 7 derniers jours, Shopping. On ouvre les annonces une à une (les plus anciennes d'abord)
// et on lit, pour la France : première diffusion, dernière diffusion, affichages. Passe si une annonce tourne en France depuis >= 90 j.
import { createRequire } from 'module';
import fs from 'fs';
const require = createRequire('/Users/redle/.claude/mcp-servers/playwright-google/node_modules/');
const { chromium } = require('playwright');
const [out, ...doms] = process.argv.slice(2); const FR = 2250;
const res = fs.existsSync(out) ? JSON.parse(fs.readFileSync(out)) : {};
const ymd = d => +d.toISOString().slice(0, 10).replace(/-/g, '');
const day = n => new Date(Date.now() - n * 864e5);
const d8 = n => n ? `${String(n).slice(0, 4)}-${String(n).slice(4, 6)}-${String(n).slice(6, 8)}` : null;
const age = n => n ? Math.round((Date.now() - new Date(d8(n)).getTime()) / 864e5) : null;
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const page = await (await browser.newContext({ locale: 'fr-FR' })).newPage();
await page.goto('https://adstransparency.google.com/?region=FR&preset-date=Last+7+days&platform=SHOPPING', { waitUntil: 'domcontentloaded', timeout: 60000 });
await page.waitForTimeout(6000);
const rpc = (svc, req) => page.evaluate(async ([svc, req]) => {
  const r = await fetch(`/anji/_/rpc/${svc}?authuser=0`, { method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' }, body: 'f.req=' + encodeURIComponent(JSON.stringify(req)) });
  return { status: r.status, text: await r.text() };
}, [svc, req]);
const wait = () => page.waitForTimeout(5000);
try {
  for (const d of doms) {
    if (res[d]) continue;
    const s = await rpc('SearchService/SearchCreatives', { "2": 100, "3": { "6": ymd(day(7)), "7": ymd(day(0)), "8": [FR], "12": { "1": d, "2": true }, "14": [4] }, "7": { "1": 1, "2": 0, "3": FR } });
    if (s.status !== 200) { console.log('HTTP', s.status, 'STOP'); break; }
    await wait();
    const L = (JSON.parse(s.text)['1'] || []).sort((a, b) => Number(a['6']?.['1']) - Number(b['6']?.['1']));
    const rec = { actives7j: L.length, annonces: [] };
    const ageGlobal = L.length ? Math.round((Date.now() / 1000 - Number(L[0]['6']?.['1'])) / 86400) : null;
    if (ageGlobal !== null && ageGlobal < 90) rec.note = `annonce la plus ancienne : ${ageGlobal} j (tous pays)`;
    for (const c of (ageGlobal !== null && ageGlobal < 90) ? [] : L.slice(0, 2)) {
      const g = await rpc('LookupService/GetCreativeById', { "1": c['1'], "2": c['2'], "5": { "1": 1, "2": 0, "3": FR } });
      await wait();
      if (g.status !== 200) { rec.err = g.status; break; }
      const det = JSON.parse(g.text)['1'] || {};
      const fr = (det['17'] || []).find(x => x['1'] === FR) || {};
      const a = { lien: `https://adstransparency.google.com/advertiser/${c['1']}/creative/${c['2']}?region=FR`, debutFR: d8(fr['7']), finFR: d8(fr['5']),
        joursFR: age(fr['7']), affMin: fr['2'] || null, affMax: fr['3'] || null, annonceur: det['22']?.['1'] || c['12'] };
      rec.annonces.push(a);
      if (a.joursFR >= 90) break;
    }
    rec.passe = rec.annonces.some(a => a.joursFR >= 90 && age(Number((a.finFR || '').replace(/-/g, ''))) <= 7 && (a.affMin || a.affMax));
    res[d] = rec; fs.writeFileSync(out, JSON.stringify(res, null, 1));
    const best = rec.annonces.reduce((m, a) => (a.joursFR || 0) > (m?.joursFR || 0) ? a : m, null);
    console.log(rec.passe ? 'OK ' : '-- ', d, '| actives 7j', L.length, best ? `| debut FR ${best.debutFR} (${best.joursFR} j) | fin ${best.finFR} | aff ${best.affMin || '?'}-${best.affMax || '+'} | ${best.annonceur}` : '');
  }
} finally { await browser.close(); }
