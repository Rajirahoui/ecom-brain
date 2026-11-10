// Forme de chaque SERP : blocs du haut vers le bas avec leur hauteur (px), sur la page 1 sauvegardée, rendue sans JS en 1280x860.
// usage: node layout.mjs serp_fr out.json [un_fichier.html]
import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const [,, DIR, OUT, ONE] = process.argv;
const files = ONE ? [ONE] : fs.readdirSync(DIR).filter(f => f.endsWith('.html') && !/_images|_shopping/.test(f));
const b = await chromium.connectOverCDP('http://127.0.0.1:9241');
const ctx = await b.newContext({ javaScriptEnabled: true, viewport: { width: 1280, height: 860 }, locale: 'fr-FR' });
const page = await ctx.newPage();
await page.route('**/*', r => r.request().url().startsWith('data:') ? r.continue() : r.abort());
const out = {};
for (const f of files) {
  await page.setContent(fs.readFileSync(DIR + '/' + f, 'utf8'), { waitUntil: 'load', timeout: 30000 }).catch(() => {});
  await page.waitForTimeout(800);
  out[f.replace('.html', '')] = await page.evaluate(() => {
    const blocks = [];
    const y = e => Math.round(e.getBoundingClientRect().top + scrollY);
    const h = e => Math.round(e.getBoundingClientRect().height);
    const lab = e => {
      const t = e.innerText || '';
      if (e.matches('#tads, #tvcap') || e.querySelector('[data-text-ad]') && !e.querySelector('#rso')) return 'ANNONCES texte';
      if (/Sponsorisé/.test(t.slice(0, 200)) && /€/.test(t) && e.querySelectorAll('img').length > 3) return 'SHOPPING sponsorisé';
      if (/^Images\b/.test(t.trim())) return 'IMAGES';
      if (/^Vidéos|^Vidéos courtes/.test(t.trim())) return 'VIDÉOS';
      if (/^Autres questions/.test(t.trim())) return 'QUESTIONS';
      if (/^(Produits|Produits populaires|Acheter|Magasins|Achetez)/.test(t.trim())) return 'PRODUITS (gratuit)';
      if (/^(Adresses|Résultats de recherche à proximité|Lieux)/.test(t.trim())) return 'LOCAL / carte';
      if (/^Recherches associées|^Recherchez des produits/.test(t.trim())) return 'RECHERCHES ASSOCIÉES';
      if (e.querySelector('h3') && e.querySelector('cite')) return 'SITE';
      return 'autre: ' + t.trim().slice(0, 40).replace(/\n/g, ' ');
    };
    const center = document.querySelector('#center_col') || document.body;
    const cands = [...center.querySelectorAll('#tvcap, #taw, #tads, #rso > div, #rso > .MjjYud > div, #botstuff > div > div, #bres')];
    for (const e of cands) { const hh = h(e); if (hh < 20) continue; if (cands.some(o => o !== e && o.contains(e) && o.id !== 'rso' && !/^(rso)$/.test(o.id) && o.matches('#rso > div') === false && false)) continue; blocks.push({ y: y(e), h: hh, b: lab(e) }); }
    blocks.sort((a, b) => a.y - b.y);
    const firstSite = blocks.find(x => x.b === 'SITE');
    return { first_site_y: firstSite ? firstSite.y : null, blocks };
  });
  if (ONE) await page.screenshot({ path: 'test_layout.png', fullPage: true });
}
fs.writeFileSync(OUT, JSON.stringify(out, null, 1));
await ctx.close(); process.exit(0);
