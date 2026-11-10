// Prix et nombre d'avis sur la 1re page Amazon US d'une requête (Chrome 9232).
import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const [,, OUT, ...QS] = process.argv;
const browser = await chromium.connectOverCDP('http://127.0.0.1:9232');
const page = await browser.contexts()[0].newPage();
const res = {};
for (const q of QS) {
  await page.goto('https://www.amazon.com/s?k=' + encodeURIComponent(q), {waitUntil: 'domcontentloaded', timeout: 60000});
  await page.waitForTimeout(4000);
  res[q] = await page.evaluate(() => [...document.querySelectorAll('div[data-component-type="s-search-result"]')].map(el => ({
    t: (el.querySelector('h2')?.innerText || '').slice(0, 90),
    txt: el.innerText.slice(0, 600),
    sp: !!el.querySelector('.puis-sponsored-label-text, [aria-label="View Sponsored information or leave ad feedback"]')
  })));
  console.log(q, res[q].length, await page.title());
  await page.waitForTimeout(6000);
}
fs.writeFileSync(OUT, JSON.stringify(res));
await page.close(); process.exit(0);
