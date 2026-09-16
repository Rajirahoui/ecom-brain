// Collecte les avis critiques Amazon.fr via le Chrome deja ouvert et authentifie (CDP 9222).
import { chromium } from 'playwright-core';
import fs from 'node:fs';

const REQUETES = [
  'suspension luminaire salle a manger',
  'suspension luminaire cuisine ilot',
  'applique murale interieur salon',
  'applique murale chambre tete de lit',
];
const PAR_REQUETE = 5;
const PAUSE = (ms) => new Promise(r => setTimeout(r, ms));

const nav = await chromium.connectOverCDP('http://localhost:9222');
const ctx = nav.contexts()[0];
const page = await ctx.newPage();

const asins = new Map();
for (const q of REQUETES) {
  await page.goto('https://www.amazon.fr/s?k=' + encodeURIComponent(q), { waitUntil: 'domcontentloaded', timeout: 60000 });
  await PAUSE(2500);
  const trouves = await page.evaluate(() => {
    const out = [];
    document.querySelectorAll('[data-asin]').forEach(el => {
      const a = el.getAttribute('data-asin');
      const t = el.querySelector('h2 span, h2');
      if (a && a.length === 10 && t) out.push([a, t.textContent.trim()]);
    });
    return out;
  });
  let n = 0;
  for (const [a, t] of trouves) {
    if (asins.has(a)) continue;
    asins.set(a, { titre: t, requete: q });
    if (++n >= PAR_REQUETE) break;
  }
  console.error(`  ${q} -> ${n} nouveaux produits`);
}
console.error(`\n${asins.size} produits a traiter\n`);

const tout = [];
for (const [asin, meta] of asins) {
  for (const filtre of ['critical', 'positive']) {
    const url = `https://www.amazon.fr/product-reviews/${asin}/?filterByStar=${filtre}&reviewerType=all_reviews&pageNumber=1&language=fr_FR`;
    try {
      await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
      await PAUSE(2200);
      const avis = await page.evaluate(() => {
        const out = [];
        document.querySelectorAll('[data-hook="review"]').forEach(r => {
          const note = r.querySelector('[data-hook="review-star-rating"] span, [data-hook="cmps-review-star-rating"] span');
          const titre = r.querySelector('[data-hook="review-title"]');
          const corps = r.querySelector('[data-hook="review-body"]');
          const date = r.querySelector('[data-hook="review-date"]');
          if (!corps) return;
          out.push({
            note: note ? note.textContent.trim() : '',
            titre: titre ? titre.textContent.trim().split('\n').pop().trim() : '',
            date: date ? date.textContent.trim() : '',
            corps: corps.innerText.replace(/\s+/g, ' ').trim(),
          });
        });
        return out;
      });
      avis.forEach(a => tout.push({ asin, produit: meta.titre, requete: meta.requete, filtre, ...a }));
      console.error(`  ${asin} ${filtre.padEnd(8)} ${avis.length} avis`);
    } catch (e) {
      console.error(`  ${asin} ${filtre} ECHEC ${String(e).slice(0, 70)}`);
    }
  }
}

fs.writeFileSync('amazon-avis.json', JSON.stringify(tout, null, 1));
console.error(`\nTOTAL ${tout.length} avis -> amazon-avis.json`);
await page.close();
await nav.close();
