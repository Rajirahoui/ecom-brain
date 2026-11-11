// Sonde Trustpilot via le Chrome debug 9251 : quels domaines ont une page d'avis, combien d'avis.
import { createRequire } from 'node:module';
const require = createRequire('C:/Users/redle/.claude/tools/chatgpt-auto/node_modules/');
const { chromium } = require('playwright-core');
const doms = process.argv.slice(2);
const b = await chromium.connectOverCDP('http://127.0.0.1:9251');
const ctx = b.contexts()[0];
const page = ctx.pages()[0] || await ctx.newPage();
const sleep = ms => new Promise(r => setTimeout(r, ms));
for (const d of doms) {
  try {
    await page.goto('https://fr.trustpilot.com/review/' + d, { waitUntil: 'domcontentloaded', timeout: 45000 });
    await sleep(1500);
    const r = await page.evaluate(() => {
      const s = document.querySelector('#__NEXT_DATA__');
      if (!s) return { err: document.title };
      const j = JSON.parse(s.textContent); const p = j.props.pageProps;
      return { build: j.buildId, n: p.businessUnit?.numberOfReviews, score: p.businessUnit?.trustScore, name: p.businessUnit?.displayName, pages: p.filters?.pagination?.totalPages, got: (p.reviews || []).length, langs: (p.filters?.reviewStatistics?.languages||[]).slice(0,5) };
    });
    console.log(d, JSON.stringify(r));
  } catch (e) { console.log(d, 'ERR', e.message.slice(0, 80)); }
  await sleep(1200);
}
await b.close();
