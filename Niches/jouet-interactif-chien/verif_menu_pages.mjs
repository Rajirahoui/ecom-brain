// Vérifie en-tête (déroulant ouvert), tiroir mobile, pages Notre histoire et Contact du thème non publié.
// Usage : node verif_menu_pages.mjs <theme_id> <dossier_sortie>
import { chromium } from '/Users/redle/.claude/mcp-servers/playwright-google/node_modules/playwright/index.mjs';
import { readFileSync, mkdirSync } from 'node:fs'; import { homedir } from 'node:os';
const [tid, out] = process.argv.slice(2); mkdirSync(out, { recursive: true });
const env = Object.fromEntries(readFileSync(homedir() + '/.shopify-tildane.env', 'utf8').split('\n').filter(l => l.includes('=')).map(l => [l.slice(0, l.indexOf('=')), l.slice(l.indexOf('=') + 1)]));
const BASE = 'https://' + env.SHOPIFY_SHOP;
const b = await chromium.launch({ channel: 'chrome', headless: true });
async function ctx(mobile) {
  const c = await b.newContext(mobile ? { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2, locale: 'fr-FR' } : { viewport: { width: 1440, height: 900 }, locale: 'fr-FR' });
  const p = await c.newPage();
  await p.goto(BASE + '/password'); await p.getByText(/mot de passe/i).first().click().catch(() => {}); await p.waitForTimeout(400);
  const f = p.locator('input[type=password]'); await f.fill(env.STOREFRONT_PASSWORD); await f.press('Enter'); await p.waitForTimeout(1500);
  await p.goto(BASE + '/?preview_theme_id=' + tid, { waitUntil: 'load' }); await p.waitForTimeout(1500);
  await p.evaluate(() => { const x = document.querySelector('#shopify-pc__banner, .shopify-pc__banner__dialog'); if (x) x.remove(); });
  return p;
}
const d = await ctx(false);
await d.locator('.tdl-dd summary').first().hover(); await d.waitForTimeout(600);
await d.screenshot({ path: out + '/entete-ordi.jpg', type: 'jpeg', quality: 80, clip: { x: 0, y: 0, width: 1440, height: 260 } });
for (const [n, u] of [['histoire', '/pages/notre-histoire'], ['contact', '/pages/contact']]) {
  await d.goto(BASE + u, { waitUntil: 'load' }); await d.waitForTimeout(1500);
  await d.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 500) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 100)); } window.scrollTo(0, 0); });
  const h = await d.evaluate(() => document.documentElement.scrollHeight);
  await d.setViewportSize({ width: 1440, height: Math.min(h, 4000) }); await d.waitForTimeout(800);
  await d.screenshot({ path: `${out}/${n}-ordi.jpg`, type: 'jpeg', quality: 75 });
  await d.setViewportSize({ width: 1440, height: 900 });
}
const m = await ctx(true);
await m.locator('[data-tdl-ouvrir]').click(); await m.waitForTimeout(600);
await m.screenshot({ path: out + '/tiroir-1.jpg', type: 'jpeg', quality: 80 });
await m.locator('[data-tdl-sous]').first().click(); await m.waitForTimeout(400);
await m.screenshot({ path: out + '/tiroir-2.jpg', type: 'jpeg', quality: 80 });
console.log('ok', await m.evaluate(() => document.querySelector('.tdl-tiroir__marque')?.textContent));
await b.close();
