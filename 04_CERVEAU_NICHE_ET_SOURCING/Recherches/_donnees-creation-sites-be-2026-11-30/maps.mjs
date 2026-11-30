// Google Maps list for « agence web <ville> » in a private context of the robot Chrome (9444): name, rating, reviews, category.
// usage: node maps.mjs out.json "agence web liège" "agence web namur" ...
import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const [,, OUT, ...QS] = process.argv;
const sleep = ms => new Promise(r => setTimeout(r, ms));
const res = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : {};
const browser = await chromium.connectOverCDP('http://127.0.0.1:9444');
const ctx = await browser.newContext({ locale: 'fr-BE', viewport: { width: 1280, height: 900 } });
const page = await ctx.newPage();
for (const q of QS) {
  if (res[q]) continue;
  await page.goto(`https://www.google.com/maps/search/${encodeURIComponent(q)}?hl=fr`, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await sleep(3000);
  for (const t of ['Tout refuser', 'Reject all']) {
    const b = page.locator(`button:has-text("${t}")`).first();
    if (await b.count() && await b.isVisible().catch(() => false)) { await b.click(); await sleep(3000); break; }
  }
  if (page.url().includes('/sorry/')) { console.log('CAPTCHA', q); process.exit(2); }
  await page.waitForSelector('div[role=feed]', { timeout: 20000 }).catch(() => {});
  // scroll the result list until the end or 120 items
  let last = 0;
  for (let i = 0; i < 40; i++) {
    const n = await page.evaluate(() => { const f = document.querySelector('div[role=feed]'); if (!f) return 0; f.scrollBy(0, 3000); return f.querySelectorAll('a.hfpxzc').length; });
    await sleep(1500);
    const end = await page.evaluate(() => /Vous êtes arrivé à la fin de la liste|You've reached the end/.test(document.body.innerText));
    if (end || (n === last && i > 3) || n >= 120) break;
    last = n;
  }
  const items = await page.evaluate(() => [...document.querySelectorAll('div[role=feed] > div')].map(d => {
    const a = d.querySelector('a.hfpxzc'); if (!a) return null;
    const name = a.getAttribute('aria-label');
    const txt = d.innerText;
    const rating = (d.querySelector('.MW4etd') || {}).innerText || '';
    const rev = ((d.querySelector('.UY7F9') || {}).innerText || '').replace(/[()\s .]/g, '');
    const lines = txt.split('\n').map(s => s.trim()).filter(Boolean);
    const cat = (lines.find(l => /·/.test(l) && !/étoile/.test(l)) || '').split('·')[0].trim();
    const sponso = /Sponsorisé/.test(txt);
    return { name, rating: rating ? parseFloat(rating.replace(',', '.')) : null, reviews: rev ? parseInt(rev, 10) : 0, cat, sponso };
  }).filter(Boolean));
  res[q] = items;
  fs.writeFileSync(OUT, JSON.stringify(res, null, 1));
  console.log(new Date().toTimeString().slice(0, 8), q, items.length, 'fiches');
  await sleep(12000 + Math.random() * 8000);
}
console.log('FINI');
await page.close(); process.exit(0);
