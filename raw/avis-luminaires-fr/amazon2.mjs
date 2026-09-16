// Vague 2 Amazon : plus de produits, segment premium inclus, 3 pages d'avis critiques par produit.
import { chromium } from 'playwright-core';
import fs from 'node:fs';

const REQUETES = [
  'suspension luminaire design salle a manger',
  'suspension luminaire laiton',
  'suspension albatre verre opale',
  'lustre suspension moderne salon',
  'applique murale laiton design',
  'applique murale plâtre gypse',
  'suspension luminaire rotin osier',
  'plafonnier design salon',
];
const PAR_REQUETE = 6, PAGES_AVIS = 3;
const PAUSE = (ms) => new Promise(r => setTimeout(r, ms));

const nav = await chromium.connectOverCDP('http://localhost:9222');
const page = await nav.contexts()[0].newPage();

const produits = new Map();
for (const q of REQUETES) {
  await page.goto('https://www.amazon.fr/s?k=' + encodeURIComponent(q), { waitUntil: 'domcontentloaded', timeout: 60000 });
  await PAUSE(2400);
  const trouves = await page.evaluate(() => {
    const out = [];
    document.querySelectorAll('[data-asin]').forEach(el => {
      const a = el.getAttribute('data-asin');
      const t = el.querySelector('h2 span, h2');
      const p = el.querySelector('.a-price .a-offscreen');
      if (a && a.length === 10 && t) out.push([a, t.textContent.trim(), p ? p.textContent.trim() : '']);
    });
    return out;
  });
  let n = 0;
  for (const [a, t, prix] of trouves) {
    if (produits.has(a)) continue;
    produits.set(a, { titre: t, prix, requete: q });
    if (++n >= PAR_REQUETE) break;
  }
  console.error(`  ${q} -> ${n}`);
}
console.error(`\n${produits.size} produits\n`);

const tout = [];
for (const [asin, meta] of produits) {
  let total = 0;
  for (let p = 1; p <= PAGES_AVIS; p++) {
    const url = `https://www.amazon.fr/product-reviews/${asin}/?filterByStar=critical&reviewerType=all_reviews&pageNumber=${p}&language=fr_FR`;
    try {
      await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
      await PAUSE(2000);
      const avis = await page.evaluate(() => {
        const out = [];
        document.querySelectorAll('[data-hook="review"]').forEach(r => {
          const n = r.querySelector('[data-hook="review-star-rating"] span, [data-hook="cmps-review-star-rating"] span');
          const t = r.querySelector('[data-hook="review-title"]');
          const c = r.querySelector('[data-hook="review-body"]');
          if (!c) return;
          out.push({
            note: n ? n.textContent.trim() : '',
            titre: t ? t.textContent.trim().split('\n').pop().trim() : '',
            corps: c.innerText.replace(/\s+/g, ' ').trim(),
          });
        });
        return out;
      });
      if (!avis.length) break;
      avis.forEach(a => tout.push({ asin, produit: meta.titre, prix: meta.prix, requete: meta.requete, ...a }));
      total += avis.length;
    } catch (e) { break; }
  }
  console.error(`  ${asin} ${(meta.prix || '?').padEnd(10)} ${String(total).padStart(3)} avis  ${meta.titre.slice(0, 48)}`);
}

fs.writeFileSync('amazon-avis2.json', JSON.stringify(tout, null, 1));
console.error(`\nTOTAL ${tout.length} avis critiques -> amazon-avis2.json`);
await page.close();
await nav.close();
