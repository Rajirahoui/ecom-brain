import { createRequire } from 'node:module';
const require = createRequire('C:/Users/redle/.claude/tools/chatgpt-auto/node_modules/');
const { chromium } = require('playwright-core');
const b = await chromium.connectOverCDP('http://127.0.0.1:9251');
const page = b.contexts()[0].pages()[0];
const sleep = ms => new Promise(r => setTimeout(r, ms));
for (const q of process.argv.slice(2)) {
  await page.goto('https://fr.trustpilot.com/search?query=' + encodeURIComponent(q), { waitUntil: 'domcontentloaded', timeout: 45000 });
  await sleep(2500);
  const r = await page.evaluate(() => [...document.querySelectorAll('a[href*="/review/"]')].map(a => a.getAttribute('href') + ' | ' + a.innerText.replace(/\s+/g,' ').slice(0,90)).slice(0, 8));
  console.log('##', q, '| title:', await page.title()); r.forEach(x => console.log('  ', x));
}
await b.close();
