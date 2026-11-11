// Avis Amazon.fr (compte de Raji connecté dans le Chrome 9251).
// Pagination Amazon 2026 : bouton « Afficher 10 commentaires supplémentaires », plafond ~100 par filtre.
// Sortie : amazon-produits.json + amazon-avis.json
import { createRequire } from 'node:module';
import fs from 'node:fs';
const require = createRequire('C:/Users/redle/.claude/tools/chatgpt-auto/node_modules/');
const { chromium } = require('playwright-core');
const sleep = ms => new Promise(r => setTimeout(r, ms));
const REQ = ['tabouret de bar', 'chaise de bar', 'tabouret de bar lot de 2', 'tabouret de bar lot de 4', 'tabouret de bar réglable', 'tabouret de bar pivotant',
  'tabouret de bar bois', 'tabouret de bar velours', 'tabouret de bar avec dossier', 'tabouret de bar industriel', 'tabouret de bar extérieur', 'tabouret de bar pliant',
  'tabouret de bar rotin', 'tabouret ilot central', 'tabouret de bar 65 cm', 'tabouret de bar scandinave', 'chaise de bar cuir', 'tabouret de bar tissu'];
const CLICS = +(process.env.CLICS || 5), MAXP = +(process.env.MAXP || 32);
const b = await chromium.connectOverCDP('http://127.0.0.1:9251');
const page = await b.contexts()[0].newPage();
const prods = new Map();
const REPRISE = fs.existsSync('amazon-produits.json');
if (REPRISE) for (const p of JSON.parse(fs.readFileSync('amazon-produits.json', 'utf8')).tous) prods.set(p.asin, p);
for (const q of (REPRISE ? [] : REQ)) {
  await page.goto('https://www.amazon.fr/s?k=' + encodeURIComponent(q), { waitUntil: 'domcontentloaded', timeout: 60000 }); await sleep(2200 + Math.random() * 1500);
  const r = await page.evaluate(() => [...document.querySelectorAll('[data-asin][data-component-type="s-search-result"]')].map(e => {
    const raw = e.querySelector('a[href*="customerReviews"] span, [aria-label*="évaluations"]')?.innerText || '';
    let n = parseFloat(raw.replace(/[()\s]/g, '').replace(',', '.')) || 0; if (/k/i.test(raw)) n *= 1000;
    return { asin: e.dataset.asin, titre: e.querySelector('h2')?.innerText || '', prix: e.querySelector('.a-price .a-offscreen')?.innerText || '', note: e.querySelector('.a-icon-alt')?.innerText || '', n };
  }));
  for (const p of r) if (p.asin && !prods.has(p.asin) && /tabouret|chaise|stool/i.test(p.titre)) prods.set(p.asin, { ...p, requete: q });
  console.log(q, '->', prods.size);
}
// Par requête, les 2 plus commentés, puis compléter par les plus gros volumes.
const PERT = /bar|comptoir|[iî]lot|cuisine|snack/i;
const all = [...prods.values()].filter(p => PERT.test(p.titre) && !/pliant portable|camping|pêche|marchepied|escabeau/i.test(p.titre));
const pick = new Map();
for (const q of REQ) all.filter(p => p.requete === q && p.n >= 15).sort((a, b) => b.n - a.n).slice(0, 2).forEach(p => pick.set(p.asin, p));
all.filter(p => p.n >= 30).sort((a, b) => b.n - a.n).forEach(p => { if (pick.size < MAXP) pick.set(p.asin, p); });
if (!REPRISE) fs.writeFileSync('amazon-produits.json', JSON.stringify({ tous: [...prods.values()], retenus: [...pick.values()] }, null, 1));
console.log('retenus', pick.size);
const avis = fs.existsSync('amazon-avis.json') ? JSON.parse(fs.readFileSync('amazon-avis.json', 'utf8')) : [];
const seen = new Set(avis.map(v => v.id || v.texte.slice(0, 80)));
const FAITS = new Set(avis.map(v => v.asin));
const STARS = ['one_star', 'two_star', 'three_star', 'four_star', 'five_star'];
let k = 0;
for (const p of pick.values()) {
  if (FAITS.has(p.asin)) { k++; continue; }
  for (const s of STARS) {
    const clics = ['one_star', 'two_star', 'three_star'].includes(s) ? CLICS : 2;
    try {
      await page.goto(`https://www.amazon.fr/product-reviews/${p.asin}/?filterByStar=${s}&reviewerType=all_reviews&sortBy=helpful`, { waitUntil: 'domcontentloaded', timeout: 60000 });
      await sleep(2000 + Math.random() * 1200);
      if (/signin/.test(page.url())) { console.log('DÉCONNECTÉ'); process.exit(3); }
      for (let c = 0; c < clics; c++) {
        const sm = page.locator('[data-hook="show-more-button"], a:has-text("commentaires supplémentaires"), span:has-text("commentaires supplémentaires")').last();
        if (!(await sm.count()) || !(await sm.isVisible().catch(() => false))) break;
        const before = await page.locator('[data-hook="review"]').count();
        await sm.click().catch(() => {}); await sleep(2200 + Math.random() * 1200);
        if ((await page.locator('[data-hook="review"]').count()) === before) break;
      }
      const r = await page.evaluate(() => [...document.querySelectorAll('[data-hook="review"]')].map(e => ({
        id: e.id, note: parseFloat((e.querySelector('[data-hook$="review-star-rating"] span, .review-rating span')?.innerText || '').replace(',', '.')) || null,
        titre: (e.querySelector('[data-hook="review-title"]')?.innerText || '').split('\n').pop().trim(),
        texte: (e.querySelector('[data-hook="review-body"]')?.innerText || '').replace(/\s+/g, ' ').trim(),
        date: e.querySelector('[data-hook="review-date"]')?.innerText || '',
        variante: e.querySelector('[data-hook="format-strip"]')?.innerText || '',
        utile: e.querySelector('[data-hook="helpful-vote-statement"]')?.innerText || '' })));
      let add = 0;
      for (const v of r) { const key = v.id || v.texte.slice(0, 80); if (!v.texte || seen.has(key)) continue; seen.add(key); avis.push({ asin: p.asin, produit: p.titre.slice(0, 120), prix: p.prix, filtre: s, ...v }); add++; }
    } catch (e) { console.log(p.asin, s, 'ERR', e.message.slice(0, 60)); }
  }
  console.log(++k, '/', pick.size, p.asin, p.titre.slice(0, 50), '| total avis', avis.length);
  fs.writeFileSync('amazon-avis.json', JSON.stringify(avis, null, 1));
}
fs.writeFileSync('amazon-avis.json', JSON.stringify(avis, null, 1));
console.log('FINI', avis.length, 'avis');
await page.close(); await b.close();
