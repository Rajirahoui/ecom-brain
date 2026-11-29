// Lecture seule : ce que charge et décide la bannière cookies Shopify sur tildane.com.
import { chromium } from '/Users/redle/.claude/mcp-servers/playwright-google/node_modules/playwright/index.mjs';
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, locale: 'fr-FR' });
await ctx.route('**/*', r => /facebook|fbcdn|google-analytics|googletagmanager|monorail|doubleclick/i.test(r.request().url()) ? r.abort() : r.continue());
const page = await ctx.newPage();
const vus = [];
page.on('response', async r => {
  const u = r.url();
  if (/privacy|consent|banner|cookie/i.test(u)) {
    let corps = '';
    try { const t = r.headers()['content-type'] || ''; if (/json/.test(t)) corps = (await r.text()).slice(0, 700); } catch (e) {}
    vus.push(r.status() + ' ' + u.slice(0, 160) + (corps ? '\n     ' + corps : ''));
  }
});
await page.goto('https://tildane.com/', { waitUntil: 'load', timeout: 60000 });
await page.waitForTimeout(8000);
console.log(vus.join('\n'));
const etat = await page.evaluate(() => {
  const cp = window.Shopify && Shopify.customerPrivacy;
  const o = { cp: !!cp, cookies: document.cookie.split('; ').map(c => c.split('=')[0]) };
  if (cp) for (const f of ['shouldShowBanner', 'getRegion', 'currentVisitorConsent', 'userCanBeTracked']) { try { o[f] = cp[f](); } catch (e) { o[f] = 'ERR'; } }
  const host = document.querySelector('#shopify-pc__banner, shopify-privacy-banner, [id^="shopify-pc"]');
  o.banniere = host ? { tag: host.tagName, id: host.id, visible: !!(host.offsetWidth || host.offsetHeight) } : null;
  return o;
});
console.log(JSON.stringify(etat, null, 1));
await browser.close();
