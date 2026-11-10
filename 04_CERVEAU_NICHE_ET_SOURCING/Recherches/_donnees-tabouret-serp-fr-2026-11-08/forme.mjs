// Forme de la SERP en direct (navigation privée, Chrome 9241, 1280x860) : position de chaque bloc et du 1er site naturel.
// usage: node forme.mjs jobs.json forme
import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const [,, JOBS, OUT] = process.argv;
const jobs = JSON.parse(fs.readFileSync(JOBS, 'utf8'));
const resFile = OUT + '/forme.json';
const done = fs.existsSync(resFile) ? JSON.parse(fs.readFileSync(resFile, 'utf8')) : {};
const sleep = ms => new Promise(r => setTimeout(r, ms));
const log = (...a) => console.log(new Date().toTimeString().slice(0, 8), ...a);
const browser = await chromium.connectOverCDP('http://127.0.0.1:9241');
const ctx = await browser.newContext({ locale: 'fr-FR', viewport: { width: 1280, height: 860 } });
const page = await ctx.newPage();
async function consent() {
  for (const t of ['Tout refuser', 'Reject all']) {
    const b = page.locator(`button:has-text("${t}")`).first();
    if (await b.count() && await b.isVisible().catch(() => false)) { await b.click(); await sleep(2500); return; }
  }
}
async function open(url) {
  await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await sleep(3000);
  if (page.url().includes('consent.google')) { await consent(); await sleep(2000); }
  await consent();
  if (page.url().includes('/sorry/') || await page.locator('#captcha-form, iframe[src*="recaptcha"]').count()) {
    log('CAPTCHA', url, '— résous-le dans la fenêtre Chrome');
    for (let i = 0; i < 720; i++) { await sleep(5000); if (!page.url().includes('/sorry/') && !(await page.locator('#captcha-form').count())) break; }
    if (page.url().includes('/sorry/')) { log('STOP captcha non résolu'); process.exit(2); }
    await sleep(3000);
  }
}
const measure = () => page.evaluate(() => {
  const Y = e => Math.round(e.getBoundingClientRect().top + scrollY);
  const H = e => Math.round(e.getBoundingClientRect().height);
  const vis = e => { const r = e.getBoundingClientRect(); return r.height > 15 && r.width > 0; };
  const col = document.querySelector('#center_col') || document.body;
  // blocs de premier niveau : enfants de #rso, plus #tvcap/#taw (annonces du haut), #botstuff, et tout bloc du center_col hors #rso
  let tops = [...document.querySelectorAll('#tvcap, #taw, #rso > div, #botstuff > div > div, #bottomads')];
  // un enfant de #rso qui ne fait que contenir d'autres blocs : on descend d'un niveau
  tops = tops.flatMap(e => (e.parentElement && e.parentElement.id === 'rso' && e.children.length > 1 && [...e.children].filter(vis).length > 1 && !e.querySelector(':scope > [role=heading], :scope > h2')) ? [...e.children] : [e]);
  const ai = [...document.querySelectorAll('#rcnt *, #center_col *')].find(e => e.childElementCount === 0 && /^Aperçu IA$|^Aperçu généré par l'IA$/.test((e.innerText || '').trim()) && vis(e));
  const out = [];
  const titleOf = e => { const h = [...e.querySelectorAll('[role="heading"], h2, h3, span')].find(x => vis(x) && x.childElementCount <= 1 && (x.innerText || '').trim().length > 2 && (x.innerText || '').trim().length < 50); return h ? h.innerText.trim() : ''; };
  for (const e of tops) {
    if (!vis(e)) continue;
    const t = (e.innerText || '').trim(); const head = titleOf(e);
    const prices = (t.match(/\d[\d\s]*,\d\d\s?€|\d+\s?€/g) || []).length;
    let b;
    if (e.querySelector('[data-text-ad]')) b = 'ANNONCES';
    else if (/Aperçu IA|Aperçu généré/.test(t.slice(0, 80))) b = 'APERÇU IA';
    else if (/^Sponsorisé|Produits sponsorisés|^Annonces/.test(t.slice(0, 60)) && prices >= 3) b = 'SHOPPING SPONSO';
    else if (/^Images/.test(t)) b = 'IMAGES';
    else if (/^(Vidéos|Vidéos courtes)/.test(t)) b = 'VIDÉOS';
    else if (/^Autres questions/.test(t)) b = 'QUESTIONS';
    else if (/^(Adresses|Lieux|Résultats de recherche à proximité|Sites Web associés)/.test(t) || e.querySelector('g-map, [data-attrid*="map"], img[src*="maps"]')) b = 'LOCAL';
    else if (/^(Recherches associées|Recherchez des produits|Autres recherches)/.test(t)) b = 'RECH. ASSOCIÉES';
    else if (/^(Discussions et forums|Ce que disent)/.test(t)) b = 'FORUMS';
    else if (/^Magasins/.test(t)) b = 'MAGASINS';
    else if (prices >= 3) b = 'PRODUITS (grille gratuite)';
    else if (e.querySelector('h3') && e.querySelector('cite')) b = 'SITE';
    else b = 'autre';
    const site = b === 'SITE' ? ((e.querySelector('.VuuXrf') || {}).innerText || (e.querySelector('cite') || {}).innerText || '').split('›')[0].trim().slice(0, 40) : head.slice(0, 40);
    out.push({ b, y: Y(e), h: H(e), t: site, n_h3: e.querySelectorAll('h3').length });
  }
  if (ai && !out.some(o => o.b === 'APERÇU IA')) out.push({ b: 'APERÇU IA', y: Y(ai), h: 0, t: '' });
  out.sort((a, b) => a.y - b.y);
  const firstSite = out.find(o => o.b === 'SITE');
  return { first_site_y: firstSite ? firstSite.y : null, n_sites: out.filter(o => o.b === 'SITE').length, page_h: document.documentElement.scrollHeight, blocks: out };
});
for (const j of jobs) {
  if (done[j.q]) continue;
  await open(`https://www.google.fr/search?q=${encodeURIComponent(j.q)}&hl=fr`);
  for (let i = 0; i < 6; i++) { await page.mouse.wheel(0, 1500); await sleep(500); }
  await page.evaluate(() => scrollTo(0, 0)); await sleep(800);
  const m = await measure();
  const f = j.q.replace(/[^a-z0-9àâçéèêëîïôûùüÿœ]+/gi, '_');
  await page.screenshot({ path: `${OUT}/${f}_ecran1.jpg`, type: 'jpeg', quality: 70 });
  await page.screenshot({ path: `${OUT}/${f}_page.jpg`, type: 'jpeg', quality: 55, fullPage: true });
  done[j.q] = m; fs.writeFileSync(resFile, JSON.stringify(done));
  log(j.q, '1er site y=', m.first_site_y, '|', m.blocks.filter(b => b.y < (m.first_site_y || 1e9)).map(b => b.b).join(' > '));
  await sleep(11000 + Math.random() * 12000);
}
log('FINI');
await page.close(); process.exit(0);
