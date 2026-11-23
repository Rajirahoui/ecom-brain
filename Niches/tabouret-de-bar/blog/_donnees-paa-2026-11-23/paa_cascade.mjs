// « Autres questions » (PAA) de Google France, déroulées en cascade.
// Google FR n'affiche pas le bloc sur « tabouret de bar » seul (Shopping + aperçu IA) :
// on part donc de requêtes-questions (seeds.json), puis on clique chaque question
// pour faire apparaître les suivantes (la « technique de l'infini » de La Meute / Jotaro).
// Chrome dédié : CDP 127.0.0.1:9281, profil C:\Users\redle\.claude\pw-tabouret-profile.
// Captcha : le script s'arrête (code 2) pour que Raji le coche ; relancer reprend sans doublon.
// Usage : node paa_cascade.mjs [maxClicsParPage=12]
import { createRequire } from 'node:module';
import fs from 'node:fs';
const require = createRequire('C:/Users/redle/.claude/tools/chatgpt-auto/node_modules/');
const { chromium } = require('playwright-core');
const sleep = ms => new Promise(r => setTimeout(r, ms));
const delai = (p, ms, quoi) => Promise.race([p, sleep(ms).then(() => { throw new Error('DELAI ' + quoi); })]);
const MAX_CLICS = Number(process.argv[2] || 12);
const seeds = JSON.parse(fs.readFileSync(new URL('./seeds.json', import.meta.url), 'utf8'));
const OUT = new URL('./paa.json', import.meta.url);
const res = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : {};
const log = (...a) => console.log(new Date().toTimeString().slice(0, 8), ...a);

const b = await chromium.connectOverCDP('http://127.0.0.1:9281');
const ctx = b.contexts()[0];
const page = ctx.pages()[0] || await ctx.newPage();

// Lit les questions du bloc, dans l'ordre d'affichage, avec le domaine de la réponse si elle est dépliée.
const lire = () => delai(page.evaluate(() => {
  const out = [];
  for (const e of document.querySelectorAll('[aria-expanded]')) {
    const q = (e.innerText || '').trim().split('\n')[0];
    if (!/\?$/.test(q) || q.length > 160) continue;
    const box = e.closest('[data-initq], .related-question-pair, [jsname="yEVEwb"]') || e.parentElement?.parentElement?.parentElement;
    let domaine = null;
    if (e.getAttribute('aria-expanded') === 'true' && box) {
      const a = [...box.querySelectorAll('a[href^="http"]')].find(x => !/google\./.test(new URL(x.href).hostname));
      if (a) domaine = new URL(a.href).hostname.replace(/^www\./, '');
    }
    out.push({ q, ouvert: e.getAttribute('aria-expanded') === 'true', domaine });
  }
  const L = document.body.innerText.split('\n').map(s => s.trim()).filter(Boolean);
  const assoc = [];
  const j = L.findIndex(s => /^(Recherches associées|Les internautes recherchent aussi)/.test(s));
  if (j >= 0) for (let k = j + 1; k < L.length && k < j + 14; k++) { if (/^(Suivant|Pages? de résultats|\d+)$/.test(L[k]) || L[k].length > 90) break; assoc.push(L[k]); }
  return { qs: out, assoc };
}), 15000, 'lecture');

for (const seed of seeds) {
  if (res[seed]) continue;
  await delai(page.goto('https://www.google.fr/search?hl=fr&gl=fr&q=' + encodeURIComponent(seed), { waitUntil: 'domcontentloaded', timeout: 45000 }), 50000, 'goto').catch(e => log('goto', e.message));
  await sleep(2500 + Math.random() * 1500);
  for (const t of ['Tout refuser', 'Reject all']) {
    const x = page.locator(`button:has-text("${t}")`).first();
    if (await x.count() && await x.isVisible().catch(() => false)) { await x.click(); await sleep(2500); }
  }
  if (page.url().includes('/sorry/') || await page.locator('#captcha-form, iframe[src*="recaptcha"]').count()) {
    await page.bringToFront();
    log('CAPTCHA sur', seed, '— Raji doit le cocher dans le Chrome 9281, puis relancer');
    fs.writeFileSync(OUT, JSON.stringify(res, null, 1));
    await b.close(); process.exit(2);
  }
  const ordre = []; const vus = new Map(); let clics = 0;
  let r = await lire().catch(() => ({ qs: [], assoc: [] }));
  for (const x of r.qs) if (!vus.has(x.q)) { vus.set(x.q, { q: x.q, rang: vus.size + 1, origine: 'initiale', domaine: null }); ordre.push(x.q); }
  // Cascade : clique la première question pas encore ouverte, relit, recommence.
  while (clics < MAX_CLICS) {
    const cible = ordre.find(q => !vus.get(q).clique);
    if (!cible) break;
    vus.get(cible).clique = true; clics++;
    const el = page.locator('[aria-expanded="false"]', { hasText: cible }).first();
    if (!(await el.count())) continue;
    await delai(el.click({ timeout: 4000 }), 6000, 'clic').catch(() => {});
    await sleep(1300 + Math.random() * 900);
    r = await lire().catch(() => r);
    for (const x of r.qs) {
      if (!vus.has(x.q)) { vus.set(x.q, { q: x.q, rang: vus.size + 1, origine: cible, domaine: null }); ordre.push(x.q); }
      if (x.domaine && !vus.get(x.q).domaine) vus.get(x.q).domaine = x.domaine;
    }
  }
  res[seed] = { paa: ordre.map(q => { const v = vus.get(q); return { q: v.q, rang: v.rang, origine: v.origine, domaine: v.domaine }; }), assoc: r.assoc, clics, date: new Date().toISOString() };
  fs.writeFileSync(OUT, JSON.stringify(res, null, 1));
  log(seed, '| PAA', ordre.length, '| clics', clics, '|', ordre.slice(0, 2).join(' / '));
  await sleep(18000 + Math.random() * 12000); // 18 à 30 s : captcha au bout de 43 recherches à 2 par minute le 23/11
}
log('FINI', Object.keys(res).length, 'requêtes');
await b.close();
