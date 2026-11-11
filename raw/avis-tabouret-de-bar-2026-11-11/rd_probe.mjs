import { createRequire } from 'node:module';
const require = createRequire('C:/Users/redle/.claude/tools/chatgpt-auto/node_modules/');
const { chromium } = require('playwright-core');
const b = await chromium.connectOverCDP('http://127.0.0.1:9251');
const page = await b.contexts()[0].newPage();
const sleep = ms => new Promise(r => setTimeout(r, ms));
for (const u of ['https://old.reddit.com/search.json?q=tabouret%20de%20bar&limit=5', 'https://www.reddit.com/search/?q=tabouret%20de%20bar&type=posts', 'https://old.reddit.com/search?q=tabouret+de+bar']) {
  const r = await page.goto(u, { waitUntil: 'domcontentloaded', timeout: 60000 }).catch(e => null);
  await sleep(3000);
  console.log(r?.status(), u, '|', (await page.title()).slice(0, 60), '|', (await page.evaluate(() => document.body.innerText.slice(0, 160))).replace(/\s+/g, ' '));
}
await page.close(); await b.close();
