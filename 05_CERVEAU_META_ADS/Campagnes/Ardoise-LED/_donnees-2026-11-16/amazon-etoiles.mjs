// Avis Amazon filtrés par étoiles, depuis le Chrome « recherche persona » (port 9290, connecté par Raji).
// Usage : node amazon-etoiles.mjs <sortie.json>
import { chromium } from 'file:///C:/Users/redle/AppData/Local/npm-cache/_npx/9833c18b2d85bc59/node_modules/playwright-core/index.mjs';
import fs from 'node:fs';

const sortie = process.argv[2];
const pause = (a, b) => new Promise(r => setTimeout(r, a + Math.floor(Math.random() * (b - a))));

// [domaine, asin, filtre, pages]
const PLAN = [
  ['com', 'B07BF2XW1H', 'one_star', 2], ['com', 'B07BF2XW1H', 'two_star', 1], ['com', 'B07BF2XW1H', 'three_star', 1], ['com', 'B07BF2XW1H', 'five_star', 2],
  ['com', 'B0GJS15WT8', 'one_star', 1], ['com', 'B0GJS15WT8', 'three_star', 1], ['com', 'B0GJS15WT8', 'five_star', 1],
  ['com', 'B0084JUNVU', 'one_star', 1], ['com', 'B0084JUNVU', 'five_star', 1],
  ['fr', 'B0GFNNXS7L', 'one_star', 1], ['fr', 'B0GFNNXS7L', 'two_star', 1], ['fr', 'B0GFNNXS7L', 'three_star', 1],
  ['fr', 'B0FDB1RRZD', 'one_star', 1], ['fr', 'B0FDB1RRZD', 'two_star', 1], ['fr', 'B0FDB1RRZD', 'three_star', 1],
  ['fr', 'B0G4C9NBDT', 'one_star', 1], ['fr', 'B0G4C9NBDT', 'three_star', 1],
];

const browser = await chromium.connectOverCDP('http://127.0.0.1:9290');
const ctx = browser.contexts()[0];
const page = await ctx.newPage();
const out = [];
let arret = false;
for (const [dom, asin, filtre, pages] of PLAN) {
  if (arret) break;
  for (let p = 1; p <= pages; p++) {
    const u = `https://www.amazon.${dom}/product-reviews/${asin}/?filterByStar=${filtre}&reviewerType=all_reviews&sortBy=helpful&pageNumber=${p}`;
    try { await page.goto(u, { waitUntil: 'domcontentloaded', timeout: 45000 }); } catch (e) { }
    await pause(3000, 5000);
    const d = await page.evaluate(() => ({
      url: location.href.slice(0, 80),
      connexion: /\/ap\/signin/.test(location.href),
      captcha: /captcha|robot/i.test(document.title + document.body.innerText.slice(0, 400)),
      revs: [...document.querySelectorAll('[data-hook="review"]')].map(r => ({
        e: (r.querySelector('[data-hook="review-star-rating"], [data-hook="cmps-review-star-rating"]')?.innerText || '').trim().slice(0, 3),
        ti: (r.querySelector('[data-hook="review-title"]')?.innerText || '').replace(/^\d[.,]\d (out of 5 stars|sur 5 étoiles)\s*/, '').trim(),
        d: (r.querySelector('[data-hook="review-date"]')?.innerText || '').trim(),
        x: (r.querySelector('[data-hook="review-body"]')?.innerText || '').trim().slice(0, 1500),
      })),
    })).catch(e => ({ err: String(e).slice(0, 100), revs: [] }));
    out.push({ dom, asin, filtre, p, ...d });
    console.log(dom, asin, filtre, p, d.revs.length, d.connexion ? 'CONNEXION' : '', d.captcha ? 'CAPTCHA' : '');
    if (d.connexion || d.captcha) { arret = d.captcha; break; }
    await pause(4000, 7000);
  }
}
fs.writeFileSync(sortie, JSON.stringify(out, null, 1), 'utf8');
await page.close();
process.exit(0); // pas de browser.close() : le Chrome reste ouvert
