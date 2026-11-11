import { createRequire } from 'node:module';
const require = createRequire('C:/Users/redle/.claude/tools/chatgpt-auto/node_modules/');
const { chromium } = require('playwright-core');
const sleep = ms => new Promise(r => setTimeout(r, ms));
const b = await chromium.connectOverCDP('http://127.0.0.1:9251');
const page = await b.contexts()[0].newPage();
await page.goto('https://www.amazon.fr/s?k=tabouret+de+bar', { waitUntil: 'domcontentloaded', timeout: 60000 }); await sleep(2500);
const prods = await page.evaluate(() => [...document.querySelectorAll('[data-asin][data-component-type="s-search-result"]')].map(e => ({ asin: e.dataset.asin, t: (e.querySelector('h2')?.innerText || '').slice(0, 60), n: e.querySelector('[aria-label*="évaluations"], a[href*="customerReviews"] span')?.innerText || '' })).slice(0, 8));
console.log(prods);
const a = prods[0].asin;
await page.goto(`https://www.amazon.fr/product-reviews/${a}/?filterByStar=one_star&reviewerType=all_reviews&pageNumber=1`, { waitUntil: 'domcontentloaded', timeout: 60000 }); await sleep(2500);
console.log(page.url().slice(0, 90), 'avis', await page.locator('[data-hook="review"]').count());
const btn = await page.evaluate(() => [...document.querySelectorAll('a,button,span.a-button')].map(e => (e.innerText || '').trim()).filter(t => /plus d.avis|suivant|Afficher/i.test(t)).slice(0, 6));
console.log('boutons', btn);
for (let k = 0; k < 3; k++) {
  const sm = page.locator('[data-hook="show-more-button"], a:has-text("Afficher plus d\'avis"), li.a-last a').first();
  if (!(await sm.count())) { console.log('pas de bouton'); break; }
  await sm.click(); await sleep(3000);
  console.log('après clic', k, await page.locator('[data-hook="review"]').count(), page.url().slice(0, 100));
}
await page.close(); await b.close();
