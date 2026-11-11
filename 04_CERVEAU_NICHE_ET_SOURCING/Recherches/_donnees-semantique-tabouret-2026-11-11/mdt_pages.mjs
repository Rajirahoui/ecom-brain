// Pages collections / guides de Monde du Tabouret lues dans le Chrome 9251 (le site renvoie 429 aux scripts).
import { createRequire } from 'node:module';
import fs from 'node:fs';
const require = createRequire('C:/Users/redle/.claude/tools/chatgpt-auto/node_modules/');
const { chromium } = require('playwright-core');
const sleep = ms => new Promise(r => setTimeout(r, ms));
const b = await chromium.connectOverCDP('http://127.0.0.1:9251');
const page = await b.contexts()[0].newPage();
const locs = async (u) => { await page.goto(u, { waitUntil: 'domcontentloaded', timeout: 45000 }); await sleep(1500); return page.evaluate(() => [...document.querySelectorAll('loc')].map(l => l.textContent.trim())); };
let L = await locs('https://mondedutabouret.fr/sitemap.xml');
let urls = [];
for (const s of L.filter(u => /collections|pages|blogs/.test(u))) { urls.push(...await locs(s)); await sleep(1500); }
urls = [...new Set(urls)].filter(u => !/\/products\//.test(u));
console.log('urls', urls.length);
const out = [];
for (const u of urls) {
  try {
    await page.goto(u, { waitUntil: 'domcontentloaded', timeout: 45000 }); await sleep(2500 + Math.random() * 2000);
    const r = await page.evaluate(() => {
      document.querySelectorAll('script,style,noscript,svg,header,footer,nav,form,iframe,[class*="menu"],[class*="header"],[class*="footer"],[class*="drawer"],[class*="newsletter"]').forEach(e => e.remove());
      const t = [...document.querySelectorAll('p,li,td,dd,summary')].map(e => e.innerText.replace(/\s+/g, ' ').trim()).filter(x => x.length > 40);
      return { titre: document.title, h1: [...document.querySelectorAll('h1')].map(h => h.innerText.trim()).join(' | '), hn: [...document.querySelectorAll('h2,h3')].map(h => h.tagName.toLowerCase() + ': ' + h.innerText.trim()).slice(0, 60), texte: [...new Set(t)].join('\n').slice(0, 40000) };
    });
    out.push({ domaine: 'mondedutabouret.fr', url: u, type: /blogs|pages/.test(u) ? 'guide' : 'collection', ...r });
  } catch (e) { console.log('ERR', u, e.message.slice(0, 50)); }
  if (out.length % 15 === 0) { fs.writeFileSync('pages_mdt.json', JSON.stringify(out, null, 1)); console.log('lues', out.length); }
}
fs.writeFileSync('pages_mdt.json', JSON.stringify(out, null, 1));
console.log('FINI', out.length);
await page.close(); await b.close();
