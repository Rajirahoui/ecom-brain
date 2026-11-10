// Google Trends : courbes 5 ans et 12 mois d'un mot, pays donné, lues dans la réponse widgetdata/multiline.
// usage: node trends.mjs "rectangle table" US out.json
import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const [,, Q, GEO, OUT] = process.argv;
const browser = await chromium.connectOverCDP('http://127.0.0.1:' + (process.env.PORT || '9232'));
const page = await browser.contexts()[0].newPage();
const res = {};
for (const [key, date] of [['5y', 'today 5-y'], ['12m', 'today 12-m'], ['all', 'all']]) {
  let got = null;
  const h = async r => { if (r.url().includes('/widgetdata/multiline')) { try { const t = await r.text(); got = JSON.parse(t.slice(t.indexOf('{'))); } catch {} } };
  page.on('response', h);
  await page.goto('https://trends.google.com/trends/explore?date=' + encodeURIComponent(date) + '&geo=' + GEO + '&q=' + encodeURIComponent(Q) + '&hl=en', {waitUntil: 'domcontentloaded', timeout: 60000});
  for (let i = 0; i < 30 && !got; i++) await page.waitForTimeout(1000);
  page.off('response', h);
  res[key] = got ? got.default.timelineData.map(x => [x.formattedTime, x.value]) : null;
  console.log(key, res[key] ? res[key].length + ' points' : 'rien', await page.title());
  await page.waitForTimeout(5000);
}
fs.writeFileSync(OUT, JSON.stringify(res));
await page.close(); process.exit(0);
