import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const b = await chromium.connectOverCDP('http://127.0.0.1:9225');
const ctx = await b.newContext({locale: 'fr-FR'});
const p = await ctx.newPage();
const res = [];
for (const u of ['https://www.monbeauberet.com/', 'https://www.monbeauberet.com/boutique/', 'https://www.monbeauberet.com/categorie-produit/beret-homme/', 'https://www.monbeauberet.com/categorie-produit/beret-femme/']) {
  try {
    await p.goto(u, {waitUntil: 'domcontentloaded', timeout: 60000}); await p.waitForTimeout(5000);
    const r = await p.evaluate(() => ({url: location.href, title: document.title, items: [...document.querySelectorAll('li.product, .product-small, .wc-block-grid__product, .type-product')].map(e => ({t: (e.querySelector('h2,h3,.woocommerce-loop-product__title,.product-title,a[title]')||{}).innerText, p: [...e.querySelectorAll('.woocommerce-Price-amount')].map(x => x.innerText.trim())})).slice(0, 80), nav: [...document.querySelectorAll('a')].map(a => a.href).filter(h => /categorie|product-category|boutique|shop/.test(h)).slice(0, 30)}));
    res.push(r); console.log(u, '->', r.url, r.items.length);
  } catch (e) { console.log('err', u, e.message.slice(0, 100)); }
  await p.waitForTimeout(4000);
}
fs.writeFileSync(process.argv[2], JSON.stringify(res));
await p.close(); await ctx.close(); process.exit(0);
