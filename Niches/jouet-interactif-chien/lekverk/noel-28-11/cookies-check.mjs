// Contrôle lecture seule de la bannière cookies de tildane.com (Chrome sans fenêtre, pixels bloqués).
import { chromium } from '/Users/redle/.claude/mcp-servers/playwright-google/node_modules/playwright/index.mjs';
const OUT = decodeURIComponent(new URL('./captures/', import.meta.url).pathname);
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2, locale: 'fr-FR' });
await ctx.route('**/*', r => /facebook|fbcdn|google-analytics|googletagmanager|monorail|doubleclick/i.test(r.request().url()) ? r.abort() : r.continue());
const page = await ctx.newPage();
const resp = await page.goto('https://tildane.com/', { waitUntil: 'load', timeout: 60000 });
await page.waitForTimeout(6000);
const info = await page.evaluate(() => {
  const cp = window.Shopify && Shopify.customerPrivacy;
  const out = { cp: !!cp };
  if (cp) {
    for (const f of ['shouldShowBanner', 'getRegion', 'currentVisitorConsent', 'getTrackingConsent', 'userCanBeTracked', 'saleOfDataRegion', 'marketingAllowed', 'analyticsProcessingAllowed']) {
      try { out[f] = typeof cp[f] === 'function' ? cp[f]() : cp[f]; } catch (e) { out[f] = 'ERR ' + e.message; }
    }
  }
  const b = document.querySelector('#shopify-pc__banner, [id*="pc__banner"], [class*="cookie" i], [id*="cookie" i]');
  out.banniere = b ? { id: b.id, cls: String(b.className).slice(0, 80), visible: !!(b.offsetWidth || b.offsetHeight), texte: b.innerText.slice(0, 200) } : null;
  out.boutons = [...document.querySelectorAll('button')].map(x => x.innerText.trim()).filter(t => /accept|refus|cookie|préférence/i.test(t));
  return out;
});
console.log('pays vu par Shopify (en-tête):', resp.headers()['cf-ipcountry'] || '?');
console.log(JSON.stringify(info, null, 1));
await page.screenshot({ path: OUT + 'cookies-' + (process.env.PAYS || 'be') + '.jpg', type: 'jpeg', quality: 80 });
await browser.close();
