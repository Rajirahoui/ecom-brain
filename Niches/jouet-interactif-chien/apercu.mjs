// Captures pleine page du thème non publié (accueil + fiche produit en brouillon), ordinateur et mobile.
// Usage : node apercu.mjs <theme_id> <url_apercu_produit> <dossier_sortie>
// Mot de passe de la vitrine lu dans ~/.shopify-tildane.env (STOREFRONT_PASSWORD). Chrome sans fenêtre.
import { chromium } from '/Users/redle/.claude/mcp-servers/playwright-google/node_modules/playwright/index.mjs';
import { readFileSync, mkdirSync } from 'node:fs';
import { homedir } from 'node:os';

const [themeId, produitUrl, sortie] = process.argv.slice(2);
const env = Object.fromEntries(readFileSync(homedir() + '/.shopify-tildane.env', 'utf8').split('\n').filter(l => l.includes('=')).map(l => [l.slice(0, l.indexOf('=')), l.slice(l.indexOf('=') + 1)]));
const BASE = 'https://' + env.SHOPIFY_SHOP;
mkdirSync(sortie, { recursive: true });
const browser = await chromium.launch({ channel: 'chrome', headless: true });

async function defiler(page) {
  await page.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 500) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); } window.scrollTo(0, 0); });
  await page.waitForTimeout(1200);
}

for (const [nom, vp, mobile] of [['ordi', { width: 1440, height: 900 }, false], ['mobile', { width: 390, height: 844 }, true]]) {
  const ctx = await browser.newContext({ viewport: vp, isMobile: mobile, hasTouch: mobile, deviceScaleFactor: mobile ? 2 : 1, locale: 'fr-FR' });
  const page = await ctx.newPage();
  await page.goto(BASE + '/password', { waitUntil: 'domcontentloaded' });
  const champ = page.locator('input[type=password]');
  if (await champ.count()) {
    if (!(await champ.first().isVisible())) { const b = page.getByText(/mot de passe|password/i).first(); if (await b.count()) await b.click().catch(() => {}); }
    await champ.first().fill(env.STOREFRONT_PASSWORD);
    await champ.first().press('Enter');
    await page.waitForLoadState('domcontentloaded'); await page.waitForTimeout(1500);
  }
  await page.goto(BASE + '/?preview_theme_id=' + themeId, { waitUntil: 'load', timeout: 60000 });
  await page.waitForTimeout(2000);
  await defiler(page);
  await page.screenshot({ path: `${sortie}/accueil-${nom}.jpg`, type: 'jpeg', quality: 80, fullPage: true });
  const cle = new URL(produitUrl).searchParams.get('preview_key');
  await page.goto(BASE + '/products_preview?preview_key=' + cle + '&preview_theme_id=' + themeId, { waitUntil: 'load', timeout: 60000 });
  await page.waitForTimeout(3000);
  await defiler(page);
  await page.screenshot({ path: `${sortie}/produit-${nom}.jpg`, type: 'jpeg', quality: 80, fullPage: true });
  const theme = await page.evaluate(() => (window.Shopify && Shopify.theme) ? Shopify.theme.name + ' ' + Shopify.theme.id : '?');
  console.log(nom, 'ok', theme, page.url().replace(/preview_key=[^&]+/, 'preview_key=X'));
  await ctx.close();
}
await browser.close();
