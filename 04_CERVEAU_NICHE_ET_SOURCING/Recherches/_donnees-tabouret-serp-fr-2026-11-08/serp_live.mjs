// Google en direct, navigation privée (contexte incognito), Chrome 9241, VPN du pays.
// usage: node serp_live.mjs <host google> <jobs.json> <out_dir>
// jobs.json = [{q, pages, images, shopping}]
import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const [,, HOST, JOBS, OUT] = process.argv;
const jobs = JSON.parse(fs.readFileSync(JOBS, 'utf8'));
const resFile = OUT + '/serp.json';
const done = fs.existsSync(resFile) ? JSON.parse(fs.readFileSync(resFile, 'utf8')) : {};
const sleep = ms => new Promise(r => setTimeout(r, ms));
const pause = () => sleep(11000 + Math.random() * 12000);
const browser = await chromium.connectOverCDP('http://127.0.0.1:9241');
const ctx = await browser.newContext({ locale: process.env.LOC || 'fr-FR', viewport: { width: 1280, height: 860 } });
const page = await ctx.newPage();
const log = (...a) => console.log(new Date().toTimeString().slice(0, 8), ...a);

async function consent() {
  for (const t of ['Reject all', 'Tout refuser', 'Accept all']) {
    const b = page.locator(`button:has-text("${t}")`).first();
    if (await b.count() && await b.isVisible().catch(() => false)) { await b.click(); await sleep(2500); return true; }
  }
  return false;
}
async function open(url) {
  await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await sleep(2500);
  if (page.url().includes('consent.google')) { await consent(); await sleep(2000); }
  await consent();
  if (page.url().includes('/sorry/') || await page.locator('#captcha-form, iframe[src*="recaptcha"]').count()) {
    log('CAPTCHA', url, '— résous-le dans la fenêtre Chrome');
    for (let i = 0; i < 720; i++) { await sleep(5000); if (!page.url().includes('/sorry/') && !(await page.locator('#captcha-form').count())) break; }
    if (page.url().includes('/sorry/')) { log('STOP captcha non résolu'); process.exit(2); }
    await sleep(3000);
  }
}
const parseWeb = () => page.evaluate(() => {
  const org = [], seen = new Set();
  const adSel = '[data-text-ad], #tads, #tadsb, #bottomads, .commercial-unit-desktop-top, .commercial-unit-desktop-rhs, .cu-container, g-scrolling-carousel';
  for (const a of document.querySelectorAll('#rso a, #botstuff a')) {
    const h3 = a.querySelector('h3'); if (!h3) continue;
    if (a.closest(adSel)) continue;
    const href = a.getAttribute('href') || '';
    if (!/^\/goto\?|^https?:/.test(href)) continue;
    const box = a.closest('.MjjYud, [data-hveid], .g') || a.parentElement;
    const cite = (box && box.querySelector('cite')) ? box.querySelector('cite').innerText.trim() : '';
    let u = href.startsWith('http') ? href : cite.replace(/\s*›\s*/g, '/').replace(/\s+/g, '');
    if (!u) continue;
    if (!/^https?:/.test(u)) u = 'https://' + u;
    try { const x = new URL(u); if (/(^|\.)google\./.test(x.hostname)) continue; } catch { continue; }
    const key = u + '|' + h3.innerText;
    if (seen.has(key)) continue; seen.add(key);
    const site = box && box.querySelector('.VuuXrf') ? box.querySelector('.VuuXrf').innerText.trim() : '';
    org.push({ u, t: h3.innerText.trim().slice(0, 120), site });
  }
  const heads = [...new Set([...document.querySelectorAll('#rso [role="heading"], #rso h2, #rso span[role="heading"]')].map(e => e.innerText.trim()).filter(s => s && s.length < 60))];
  const ads = document.querySelectorAll('[data-text-ad]').length;
  const spons = [...document.querySelectorAll('span, div')].filter(e => e.childElementCount === 0 && /^(Sponsored( products)?|Sponsorisé)$/.test(e.innerText.trim())).length;
  return { org, heads, ads, spons };
});
const parseImages = () => page.evaluate(() => {
  const out = [];
  for (const e of document.querySelectorAll('[data-lpage]')) out.push(e.getAttribute('data-lpage'));
  if (!out.length) for (const a of document.querySelectorAll('a[href^="http"]')) { try { const x = new URL(a.href); if (!/(^|\.)(google|gstatic|youtube)\./.test(x.hostname)) out.push(a.href); } catch {} }
  return [...new Set(out)];
});

for (const j of jobs) {
  if (done[j.q]?.complete) continue;
  const r = done[j.q] || { pages: [] };
  const base = `https://${HOST}/search?q=${encodeURIComponent(j.q)}&hl=${process.env.HL || 'fr'}`;
  for (let p = r.pages.length; p < (j.pages || 1); p++) {
    await open(base + (p ? `&start=${p * 10}` : ''));
    const w = await parseWeb();
    if (p === 0) fs.writeFileSync(`${OUT}/${j.q.replace(/[^a-z0-9]+/gi, '_')}.html`, await page.content());
    r.pages.push(w);
    done[j.q] = r; fs.writeFileSync(resFile, JSON.stringify(done));
    log(j.q, 'page', p + 1, 'organiques', w.org.length, 'annonces', w.ads, '| 1ers:', w.org.slice(0, 3).map(o => new URL(o.u).hostname.replace(/^www\./, '')).join(', '));
    await pause();
  }
  if (j.images && !r.images) {
    await open(base + '&udm=2'); await page.mouse.wheel(0, 3000); await sleep(2500);
    r.images = await parseImages(); log(j.q, 'images', r.images.length);
    fs.writeFileSync(`${OUT}/${j.q.replace(/[^a-z0-9]+/gi, '_')}_images.html`, await page.content());
    done[j.q] = r; fs.writeFileSync(resFile, JSON.stringify(done)); await pause();
  }
  if (j.shopping && !r.shopping) {
    await open(base + '&udm=28'); await page.mouse.wheel(0, 2500); await sleep(3000);
    r.shopping = await page.evaluate(() => document.body.innerText.slice(0, 20000));
    await page.screenshot({ path: `${OUT}/${j.q.replace(/[^a-z0-9]+/gi, '_')}_shopping.png`, fullPage: false });
    fs.writeFileSync(`${OUT}/${j.q.replace(/[^a-z0-9]+/gi, '_')}_shopping.html`, await page.content());
    log(j.q, 'shopping lu');
    done[j.q] = r; fs.writeFileSync(resFile, JSON.stringify(done)); await pause();
  }
  r.complete = true; done[j.q] = r; fs.writeFileSync(resFile, JSON.stringify(done));
}
log('FINI');
await page.close(); process.exit(0);
