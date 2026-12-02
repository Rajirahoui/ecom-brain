// Test en ligne de l'option « +7 feutres » (02/12) : Chrome sans fenêtre, pixels et statistiques bloqués.
// Pour chaque cas : panier vidé, palier choisi, option cochée ou non, clic « Ajouter au panier », puis lecture
// du tiroir (lignes, prix, total) et de /cart.js. Compte aussi les évènements product_added_to_cart envoyés.
// Usage : node test-panier.mjs <dossier_captures>
import { chromium } from '/Users/redle/.claude/mcp-servers/playwright-google/node_modules/playwright/index.mjs';
import { mkdirSync } from 'node:fs';

const BASE = 'https://tildane.com', FICHE = BASE + '/products/ardoise-lumineuse-led';
const sortie = process.argv[2] || 'captures';
mkdirSync(sortie, { recursive: true });
// Chrome debug déjà ouvert (sans fenêtre, vrai user-agent) : Cloudflare bloque le Chrome lancé par Playwright (« HeadlessChrome »).
// On n'y ouvre qu'un contexte à part, fermé à la fin ; jamais browser.close() (il tuerait ce Chrome).
const browser = await chromium.connectOverCDP('http://127.0.0.1:' + (process.env.PORT || 9450));
let ajouts = 0, ctx, page;
async function neuf() {
  if (ctx) await ctx.close();
  ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, locale: 'fr-FR' });
  await ctx.route(/facebook\.(net|com)|google-analytics|googletagmanager|tiktok|clarity|monorail-edge|\/api\/collect|web-pixels/, async (route) => {
  const corps = route.request().postData() || '';
  ajouts += (corps.match(/product_added_to_cart/g) || []).length;
  await route.abort();
  });
  page = await ctx.newPage();
}
const pause = (ms) => page.waitForTimeout(ms);

async function cas(nom, palier, option) {
  await neuf();
  await pause(10000); // frein anti-429 / anti-robot de Shopify
  await page.goto(FICHE, { waitUntil: 'load', timeout: 60000 });
  await page.waitForFunction(() => !/Un instant/.test(document.title), null, { timeout: 60000 }).catch(() => {});
  await page.waitForSelector('input[name="tdn-palier"]', { state: 'attached', timeout: 30000 }).catch(async () => {
    console.log('paliers absents :', page.url(), await page.title()); await page.screenshot({ path: `${sortie}/erreur-${nom}.jpg` }); throw new Error('fiche non chargée');
  });
  await pause(2500);
  const avant = ajouts;
  await page.evaluate(([palier, option]) => {
    const r = document.querySelector(`input[name="tdn-palier"][value="${palier}"]`);
    r.checked = true; r.dispatchEvent(new Event('change', { bubbles: true }));
    const a = document.querySelector('[data-tdn-ajout]');
    if (a) { a.checked = option; a.dispatchEvent(new Event('change', { bubbles: true })); }
  }, [palier, option]);
  await pause(400);
  const prixFiche = await page.evaluate((p) => {
    const l = document.querySelector(`input[name="tdn-palier"][value="${p}"]`).closest('.tdn-palier');
    return l.querySelector('[data-tdn-palier-prix]').textContent.trim();
  }, palier);
  await page.evaluate(() => document.querySelector('form[action*="/cart/add"] [type=submit]').click());
  await page.waitForFunction(() => { const z = document.querySelector('#tdnp-panier-contenu'); return z && !z.classList.contains('tdnp-attente') && z.querySelector('.tdnp-tp-art'); }, null, { timeout: 20000 });
  await pause(2500);
  const tiroir = await page.evaluate(() => ({
    lignes: [...document.querySelectorAll('#tdnp-panier-contenu .tdnp-tp-art')].map((l) => [
      (l.querySelector('.tdnp-tp-nom') || {}).textContent?.trim(),
      (l.querySelector('.tdnp-tp-opt') || {}).textContent?.trim() || '',
      (l.querySelector('.tdnp-tp-prix') || {}).textContent?.replace(/\s+/g, ' ').trim(),
      (l.querySelector('img') || {}).src ? 'photo' : 'SANS PHOTO',
    ].join(' | ')),
    total: document.querySelector('#tdnp-panier-contenu .tdnp-tp-totaux b')?.textContent.trim(),
    pastille: document.querySelector('.tdnp-tp-nb')?.textContent.trim(),
  }));
  const cart = await page.evaluate(() => fetch('/cart.js').then((r) => r.json()));
  console.log(`\n== ${nom} : fiche ${prixFiche}`);
  tiroir.lignes.forEach((l) => console.log('   ', l));
  console.log(`    total tiroir ${tiroir.total} · /cart.js ${(cart.total_price / 100).toFixed(2)} € · articles ${cart.items.map((i) => i.quantity + 'x ' + i.title).join(', ')} · product_added_to_cart envoyés : ${ajouts - avant}`);
  await page.screenshot({ path: `${sortie}/${nom}.jpg`, type: 'jpeg', quality: 80 });
}

await cas('1-ardoise-sans-option', 1, false);
await cas('1-ardoise-plus-7', 1, true);
// Suppression de l'ardoise : les « 7 feutres » doivent partir avec elle.
await page.evaluate(() => {
  const l = [...document.querySelectorAll('#tdnp-panier-contenu .tdnp-tp-art')].find((x) => !x.hasAttribute('data-tdnp-feutres'));
  l.querySelector('.tdnp-tp-suppr').click();
});
await pause(5000);
const reste = await page.evaluate(() => fetch('/cart.js').then((r) => r.json()));
console.log(`\n== ardoise retirée : reste ${reste.item_count} article(s) ${reste.items.map((i) => i.title).join(', ')}`);
await cas('2-ardoises-plus-7', 2, true);
await cas('3-ardoises-plus-7', 3, true);
if (ctx) await ctx.close();
process.exit(0);
