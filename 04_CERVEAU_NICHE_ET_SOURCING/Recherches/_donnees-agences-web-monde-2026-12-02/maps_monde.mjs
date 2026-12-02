// Google Maps, liste des agences web par ville, dans le monde : nom, note, avis, catégorie, site.
// Chrome installé, sans fenêtre, profil dédié. Reprend là où il s'est arrêté (une clé par recherche).
// usage : node maps_monde.mjs maps.json
import { createRequire } from 'node:module';
import fs from 'node:fs';
const require = createRequire('C:/Users/redle/AppData/Local/npm-cache/_npx/9833c18b2d85bc59/node_modules/');
const { chromium } = require('playwright-core');

const OUT = process.argv[2] || 'maps.json';
const sleep = ms => new Promise(r => setTimeout(r, ms));
// [recherche, langue]
const QS = [
  ['agence web Paris', 'fr'], ['agence web Lyon', 'fr'], ['agence web Marseille', 'fr'], ['agence web Bordeaux', 'fr'],
  ['agence web Lille', 'fr'], ['agence web Nantes', 'fr'], ['agence web Toulouse', 'fr'], ['agence web Nice', 'fr'],
  ['agence web Strasbourg', 'fr'], ['agence web Montpellier', 'fr'], ['agence web Rennes', 'fr'],
  ['agence web Bruxelles', 'fr'], ['agence web Liège', 'fr'], ['agence web Namur', 'fr'], ['agence web Charleroi', 'fr'],
  ['agence web Genève', 'fr'], ['agence web Lausanne', 'fr'], ['agence web Luxembourg', 'fr'],
  ['agence web Montréal', 'fr'], ['agence web Québec', 'fr'], ['agence web Casablanca', 'fr'],
  ['web design agency New York', 'en'], ['web design agency Los Angeles', 'en'], ['web design agency Miami', 'en'],
  ['web design agency Chicago', 'en'], ['web design agency Dallas', 'en'], ['web design agency Austin', 'en'],
  ['web design agency Houston', 'en'], ['web design agency San Diego', 'en'], ['web design agency Denver', 'en'],
  ['web design agency Atlanta', 'en'], ['web design agency Phoenix', 'en'], ['web design agency Seattle', 'en'],
  ['web design agency Boston', 'en'], ['web design agency San Francisco', 'en'], ['web design agency Las Vegas', 'en'],
  ['web design agency London', 'en'], ['web design agency Manchester', 'en'], ['web design agency Dublin', 'en'],
  ['web design agency Toronto', 'en'], ['web design agency Vancouver', 'en'],
  ['web design agency Sydney', 'en'], ['web design agency Melbourne', 'en'], ['web design agency Brisbane', 'en'],
  ['web design agency Auckland', 'en'], ['web design agency Dubai', 'en'], ['web design agency Singapore', 'en'],
  ['web design agency Amsterdam', 'en'], ['Webdesign Agentur Berlin', 'de'], ['Webdesign Agentur Zürich', 'de'],
  ['agencia diseño web Barcelona', 'es'], ['agencia diseño web Madrid', 'es'], ['web agency Milano', 'it'],
];

const res = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : {};
const browser = await chromium.launch({ channel: 'chrome', headless: true });

for (const [q, hl] of QS) {
  if (res[q]) continue;
  const ctx = await browser.newContext({ locale: hl === 'fr' ? 'fr-FR' : 'en-US', viewport: { width: 1280, height: 900 } });
  const page = await ctx.newPage();
  try {
    await page.goto(`https://www.google.com/maps/search/${encodeURIComponent(q)}?hl=${hl}`, { waitUntil: 'domcontentloaded', timeout: 60000 });
    await sleep(3500);
    for (const t of ['Tout refuser', 'Reject all', 'Alle ablehnen', 'Rechazar todo', 'Rifiuta tutto']) {
      const b = page.locator(`button:has-text("${t}")`).first();
      if (await b.count() && await b.isVisible().catch(() => false)) { await b.click(); await sleep(3500); break; }
    }
    if (page.url().includes('/sorry/')) { console.log('CAPTCHA', q); await browser.close(); process.exit(2); }
    await page.waitForSelector('div[role=feed]', { timeout: 25000 }).catch(() => {});
    let last = 0;
    for (let i = 0; i < 20; i++) {
      const n = await page.evaluate(() => { const f = document.querySelector('div[role=feed]'); if (!f) return 0; f.scrollBy(0, 3000); return f.querySelectorAll('a.hfpxzc').length; });
      await sleep(1600);
      if ((n === last && i > 3) || n >= 80) break;
      last = n;
    }
    const items = await page.evaluate(() => [...document.querySelectorAll('div[role=feed] > div')].map(d => {
      const a = d.querySelector('a.hfpxzc'); if (!a) return null;
      const txt = d.innerText;
      const rating = (d.querySelector('.MW4etd') || {}).innerText || '';
      const rev = ((d.querySelector('.UY7F9') || {}).innerText || '').replace(/[()\s.,\u202f\u00a0]/g, '');
      const lines = txt.split('\n').map(s => s.trim()).filter(Boolean);
      const cat = (lines.find(l => /·/.test(l) && !/étoile|star|Stern|estrella|stell/i.test(l)) || '').split('·')[0].trim();
      const site = [...d.querySelectorAll('a')].map(x => x.href).find(h => h && !/google\./.test(h)) || '';
      return { name: a.getAttribute('aria-label'), maps: a.href, rating: rating ? parseFloat(rating.replace(',', '.')) : null,
        reviews: rev ? parseInt(rev, 10) : 0, cat, site, sponso: /Sponsoris|Sponsored|Gesponsert|Patrocinado|Sponsorizzato/.test(txt) };
    }).filter(Boolean));
    res[q] = items;
    fs.writeFileSync(OUT, JSON.stringify(res, null, 1));
    console.log(new Date().toTimeString().slice(0, 8), q, items.length, 'fiches');
  } catch (e) {
    console.log('ERREUR', q, e.message.slice(0, 150));
  }
  await ctx.close();
  await sleep(15000 + Math.random() * 10000);
}
console.log('FINI');
await browser.close();
process.exit(0);
