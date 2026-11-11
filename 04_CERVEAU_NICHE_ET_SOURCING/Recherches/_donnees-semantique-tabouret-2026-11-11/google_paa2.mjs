// « Autres questions » de Google FR. Google ne les affiche que sur les requêtes de type question,
// pas sur « tabouret de bar velours » : on interroge donc « comment choisir <page> » et la 1re question « I » de la page.
// Chrome 9251, captcha : la fenêtre passe au premier plan et on attend 10 min que Raji clique.
import { createRequire } from 'node:module';
import fs from 'node:fs';
const require = createRequire('C:/Users/redle/.claude/tools/chatgpt-auto/node_modules/');
const { chromium } = require('playwright-core');
const sleep = ms => new Promise(r => setTimeout(r, ms));
const sel = JSON.parse(fs.readFileSync('selection_questions.json', 'utf8')); // {page: [requêtes]}
const OUT = 'google_paa.json';
const res = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : {};
const b = await chromium.connectOverCDP('http://127.0.0.1:9251');
const ctx = b.contexts().find(c => c.pages().some(p => /google\./.test(p.url()))) || await b.newContext({ locale: 'fr-FR', viewport: { width: 1280, height: 900 } });
const page = ctx.pages().find(p => /google\./.test(p.url())) || await ctx.newPage();
await page.bringToFront();
const log = (...a) => console.log(new Date().toTimeString().slice(0, 8), ...a);
const lire = () => page.evaluate(() => {
  // Le libellé « Autres questions » n'apparaît pas toujours dans le texte : on garde les lignes-questions courtes de la page.
  const L = document.body.innerText.split(/\n/).map(s => s.trim()).filter(Boolean);
  const q = new URLSearchParams(location.search).get('q') || '';
  const out = { paa: [], assoc: [] };
  for (const s of L) if (/\?$/.test(s) && s.length < 130 && /^(Comment|Quel|Quelle|Quels|Quelles|Pourquoi|Combien|Est-ce|Est-il|Est-elle|Peut-on|Faut-il|Où|Qu'|Que |Quand|Doit-on|Y a-t-il|Le |La |Les |Un |Une )/i.test(s) && s.toLowerCase() !== q.toLowerCase() + ' ?') out.paa.push(s);
  out.paa = [...new Set(out.paa)];
  let j = L.findIndex(s => /^(Recherches associées|Les internautes recherchent aussi)/.test(s));
  if (j >= 0) for (let k = j + 1; k < L.length && k < j + 20; k++) { if (/^(Suivant|\d+)$/.test(L[k]) || L[k].length > 90) break; out.assoc.push(L[k]); }
  return out;
});
for (const [pg, reqs] of Object.entries(sel)) {
  for (const q of reqs) {
    const key = pg + ' || ' + q;
    if (res[key]) continue;
    await page.goto('https://www.google.fr/search?hl=fr&gl=fr&q=' + encodeURIComponent(q), { waitUntil: 'domcontentloaded', timeout: 60000 }).catch(() => {});
    await sleep(2500);
    for (const t of ['Tout refuser', 'Reject all']) { const x = page.locator(`button:has-text("${t}")`).first(); if (await x.count() && await x.isVisible().catch(() => false)) { await x.click(); await sleep(2000); } }
    if (page.url().includes('/sorry/') || await page.locator('#captcha-form').count()) {
      await page.bringToFront(); log('CAPTCHA — clique dans la fenêtre Chrome', q);
      let ok = false; for (let i = 0; i < 120; i++) { await sleep(5000); if (!page.url().includes('/sorry/')) { ok = true; break; } }
      if (!ok) { log('STOP captcha non résolu'); process.exit(2); }
      log('captcha passé'); await sleep(3000);
    }
    let r = await lire().catch(() => ({ paa: [], assoc: [] }));
    for (const pq of r.paa.slice(0, 2)) { await page.getByText(pq, { exact: true }).first().click({ timeout: 3000 }).catch(() => {}); await sleep(1500); }
    if (r.paa.length) { if (!/google\./.test(page.url())) { await page.goBack().catch(() => {}); await sleep(1500); } r = await lire().catch(() => r); }
    res[key] = r; fs.writeFileSync(OUT, JSON.stringify(res, null, 1));
    log(pg, '|', q, '| PAA', r.paa.length, '|', r.paa.slice(0, 2).join(' / '));
    await sleep(8000 + Math.random() * 6000);
  }
}
log('FINI', Object.keys(res).length);
await b.close();
