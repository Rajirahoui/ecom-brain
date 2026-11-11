// Questions « Autres questions posées » (PAA) + « Recherches associées » de Google FR, par collection.
// Chrome 9251, contexte de navigation privée, pauses longues. Captcha : on attend 10 min puis on s'arrête proprement.
import { createRequire } from 'node:module';
import fs from 'node:fs';
const require = createRequire('C:/Users/redle/.claude/tools/chatgpt-auto/node_modules/');
const { chromium } = require('playwright-core');
const sleep = ms => new Promise(r => setTimeout(r, ms));
const cand = JSON.parse(fs.readFileSync('candidats.json', 'utf8'));
const Q = Object.keys(cand);
const OUT = 'google_paa.json';
const res = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : {};
const b = await chromium.connectOverCDP('http://127.0.0.1:9251');
const ctx = await b.newContext({ locale: 'fr-FR', viewport: { width: 1280, height: 900 } });
const page = await ctx.newPage();
await page.bringToFront();
const log = (...a) => console.log(new Date().toTimeString().slice(0, 8), ...a);
async function consent() { for (const t of ['Tout refuser', 'Reject all', 'Tout accepter']) { const x = page.locator(`button:has-text("${t}")`).first(); if (await x.count() && await x.isVisible().catch(() => false)) { await x.click(); await sleep(2000); return; } } }
for (const q of Q) {
  if (res[q]) continue;
  await page.goto('https://www.google.fr/search?hl=fr&gl=fr&q=' + encodeURIComponent(q), { waitUntil: 'domcontentloaded', timeout: 60000 }).catch(() => {});
  await sleep(2500); await consent();
  if (page.url().includes('/sorry/') || await page.locator('#captcha-form').count()) {
    log('CAPTCHA sur', q, '— attente 10 min max'); await page.bringToFront();
    let ok = false; for (let i = 0; i < 120; i++) { await sleep(5000); if (!page.url().includes('/sorry/')) { ok = true; break; } }
    if (!ok) { log('STOP captcha'); break; }
    await sleep(3000);
  }
  // déplier les 2 premières questions pour en faire apparaître d'autres
  for (let k = 0; k < 3; k++) {
    const items = page.locator('[data-q]');
    const n = await items.count(); if (!n || k >= n) break;
    await items.nth(k).click({ timeout: 4000 }).catch(() => {}); await sleep(1800);
  }
  const r = await page.evaluate(() => ({
    paa: [...new Set([...document.querySelectorAll('[data-q]')].map(e => e.getAttribute('data-q')).filter(Boolean))],
    assoc: [...new Set([...document.querySelectorAll('#botstuff a[href*="/search?"], #bres a[href*="/search?"]')].map(a => a.innerText.replace(/\s+/g, ' ').trim()).filter(t => t && t.length < 90 && !/^(Suivant|Précédent|\d+)$/.test(t)))]
  }));
  res[q] = r; fs.writeFileSync(OUT, JSON.stringify(res, null, 1));
  log(q, '| PAA', r.paa.length, '| assoc', r.assoc.length, '|', r.paa.slice(0, 3).join(' / '));
  await sleep(14000 + Math.random() * 12000);
}
log('FINI', Object.keys(res).length, '/', Q.length);
await ctx.close(); await b.close();
