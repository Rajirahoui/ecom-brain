// Captures « Promo Noël » sur tildane.com en ligne (Chrome sans fenêtre, pixels et statistiques bloqués).
import { chromium } from '/Users/redle/.claude/mcp-servers/playwright-google/node_modules/playwright/index.mjs';
const SITE = 'https://tildane.com', OUT = decodeURIComponent(new URL('./captures/', import.meta.url).pathname);
const BLOQUE = /facebook|fbcdn|google-analytics|googletagmanager|monorail|doubleclick|tiktok|klaviyo|\/api\/collect|web-pixels/i;
const browser = await chromium.launch({ channel: 'chrome', headless: true });
async function contexte(vp, mobile, cadeauxFinis) {
  const ctx = await browser.newContext({ viewport: vp, isMobile: mobile, hasTouch: mobile, deviceScaleFactor: 2, locale: 'fr-FR' });
  await ctx.route('**/*', r => BLOQUE.test(r.request().url()) ? r.abort() : r.continue());
  if (cadeauxFinis) await ctx.addInitScript(() => { try { localStorage.setItem('tdnCadeauxReste', '0'); } catch (e) {} });
  return ctx;
}
async function cookies(page) {
  for (const t of [/tout accepter/i, /accepter/i, /accept/i]) {
    const b = page.getByRole('button', { name: t }).first();
    if (await b.isVisible().catch(() => false)) { await b.click().catch(() => {}); await page.waitForTimeout(600); return; }
  }
}
// 1. Barre du haut, téléphone et ordinateur
for (const [nom, vp, m] of [['mobile', { width: 390, height: 844 }, true], ['ordi', { width: 1440, height: 900 }, false]]) {
  const ctx = await contexte(vp, m, false), page = await ctx.newPage();
  await page.goto(SITE + '/', { waitUntil: 'load', timeout: 60000 }); await cookies(page); await page.waitForTimeout(2500);
  const barre = await page.locator('[data-tdn-decompte]').first().innerText().catch(() => 'ABSENTE');
  console.log(nom, 'barre :', barre.replace(/\s+/g, ' '), '| thème', await page.evaluate(() => Shopify.theme.name));
  await page.screenshot({ path: OUT + `1-barre-${nom}.jpg`, type: 'jpeg', quality: 85, clip: { x: 0, y: 0, width: vp.width, height: m ? 420 : 380 } });
  await ctx.close();
}
// 2. Fiche, offre cadeaux finie : en-tête « Promo Noël » + fin de l'offre
{
  const ctx = await contexte({ width: 390, height: 844 }, true, true), page = await ctx.newPage();
  await page.goto(SITE + '/products/ardoise-lumineuse-led', { waitUntil: 'load', timeout: 60000 }); await cookies(page); await page.waitForTimeout(2500);
  const tete = page.locator('[data-tdn-tete-bf]').first();
  console.log('fiche en-tête :', (await tete.innerText().catch(() => 'ABSENT')).replace(/\s+/g, ' '));
  await tete.scrollIntoViewIfNeeded(); await page.evaluate(() => window.scrollBy(0, -120)); await page.waitForTimeout(800);
  await page.screenshot({ path: OUT + '2-fiche-offre-mobile.jpg', type: 'jpeg', quality: 85 });
  // 3. Panier : 2 ardoises
  const v = await page.evaluate(async () => (await (await fetch('/products/ardoise-lumineuse-led.js')).json()).variants[0].id);
  await page.evaluate(async id => { await fetch('/cart/add.js', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ items: [{ id, quantity: 2 }] }) }); }, v);
  const panier = await page.evaluate(async () => { const c = await (await fetch('/cart.js')).json(); return { total: c.total_price, remises: c.cart_level_discount_applications.map(d => d.title), lignes: c.items.map(i => [i.quantity, i.title, i.line_level_discount_allocations.map(a => a.discount_application.title)]) }; });
  console.log('panier :', JSON.stringify(panier));
  await page.goto(SITE + '/cart', { waitUntil: 'load', timeout: 60000 }); await page.waitForTimeout(2500);
  await page.screenshot({ path: OUT + '3-panier-mobile.jpg', type: 'jpeg', quality: 85, fullPage: true });
  // 4. Paiement (sans payer) : récapitulatif
  const cookiesPanier = await ctx.cookies();
  const ctx2 = await contexte({ width: 1440, height: 1000 }, false, true); await ctx2.addCookies(cookiesPanier.filter(c => /tildane/.test(c.domain)));
  const p2 = await ctx2.newPage();
  await p2.goto(SITE + '/checkout', { waitUntil: 'load', timeout: 90000 }); await p2.waitForTimeout(6000);
  const resume = await p2.locator('body').innerText();
  console.log('paiement :', (resume.match(/.{0,40}(Noël|Black).{0,60}/gi) || []).join(' || '));
  await p2.screenshot({ path: OUT + '4-paiement-ordi.jpg', type: 'jpeg', quality: 85 });
  await ctx2.close(); await ctx.close();
}
await browser.close();
