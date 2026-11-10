// Google en direct, page 1, contexte privé dans Chrome 9232, VPN du pays (vérifié avant).
// usage: node live.mjs <host google> <gl> <out.json> "q1" "q2" ...
import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const [,, HOST, GL, OUT, ...QS] = process.argv;
const done = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : {};
const sleep = ms => new Promise(r => setTimeout(r, ms));
const log = (...a) => console.log(new Date().toTimeString().slice(0, 8), ...a);
const browser = await chromium.connectOverCDP('http://127.0.0.1:' + (process.env.PORT || '9232'));
const ctx = await browser.newContext({ locale: GL === 'us' ? 'en-US' : 'en-GB', viewport: { width: 1280, height: 900 } });
const page = await ctx.newPage();
async function consent() {
  for (const t of ['Reject all', 'Accept all', 'Tout refuser']) {
    const b = page.locator(`button:has-text("${t}")`).first();
    if (await b.count() && await b.isVisible().catch(() => false)) { await b.click(); await sleep(2500); return; }
  }
}
let first = true;
for (const q of QS) {
  if (done[q]) continue;
  if (!first) await sleep(30000 + Math.random() * 15000);
  first = false;
  await page.goto(`https://${HOST}/search?q=${encodeURIComponent(q)}&hl=en&gl=${GL}&num=10`, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await sleep(3000);
  if (page.url().includes('consent.google')) { await consent(); await sleep(2000); }
  await consent();
  if (page.url().includes('/sorry/') || await page.locator('#captcha-form, iframe[src*="recaptcha"]').count()) {
    log('CAPTCHA', q, '— à résoudre dans la fenêtre Chrome 9232');
    for (let i = 0; i < 120; i++) { await sleep(5000); if (!page.url().includes('/sorry/') && !(await page.locator('#captcha-form').count())) break; }
    if (page.url().includes('/sorry/')) { log('STOP captcha non résolu'); break; }
    await sleep(3000);
  }
  const r = await page.evaluate(() => {
    const org = [], seen = new Set();
    const adSel = '[data-text-ad], #tads, #tadsb, #bottomads, .commercial-unit-desktop-top, .commercial-unit-desktop-rhs, .cu-container, g-scrolling-carousel';
    for (const a of document.querySelectorAll('#rso a, #botstuff a')) {
      const h3 = a.querySelector('h3'); if (!h3 || a.closest(adSel)) continue;
      const href = a.getAttribute('href') || '';
      if (!/^\/goto\?|^https?:/.test(href)) continue;
      const box = a.closest('.MjjYud, [data-hveid], .g') || a.parentElement;
      const cite = box && box.querySelector('cite') ? box.querySelector('cite').innerText.trim() : '';
      let u = href.startsWith('http') ? href : cite.replace(/\s*›\s*/g, '/').replace(/\s+/g, '');
      if (!u) continue;
      if (!/^https?:/.test(u)) u = 'https://' + u;
      let host; try { host = new URL(u).hostname.replace(/^www\./, ''); } catch { continue; }
      if (/(^|\.)google\./.test(host) || seen.has(u + h3.innerText)) continue;
      seen.add(u + h3.innerText); org.push({ d: host, u, t: h3.innerText.trim().slice(0, 110) });
    }
    const shop = [...new Set([...document.querySelectorAll('[data-dtld]')].map(e => e.getAttribute('data-dtld')))];
    const textAds = document.querySelectorAll('[data-text-ad]').length;
    return { org: org.slice(0, 12), shop, textAds };
  });
  done[q] = r; fs.writeFileSync(OUT, JSON.stringify(done));
  log(q, '| org', r.org.length, '| top5:', r.org.slice(0, 5).map(o => o.d).join(', '), '| shopping', r.shop.length);
}
log('FINI');
await page.close(); await ctx.close(); process.exit(0);
