// Collecte Trustpilot via le Chrome debug 9251 (Trustpilot refuse curl : 403).
// Appels JSON Next.js (_next/data) depuis la page, plus rapide que de rendre chaque page.
// usage: node tp_collect.mjs <domaine> [maxPages]
import { createRequire } from 'node:module';
import fs from 'node:fs';
const require = createRequire('C:/Users/redle/.claude/tools/chatgpt-auto/node_modules/');
const { chromium } = require('playwright-core');
const [,, DOM, MAXP = '9999'] = process.argv;
const out = `tp_${DOM.replace(/[^\w.-]/g, '_')}.json`;
const b = await chromium.connectOverCDP('http://127.0.0.1:9251');
const page = b.contexts()[0].pages()[0];
const sleep = ms => new Promise(r => setTimeout(r, ms));
await page.goto('https://fr.trustpilot.com/review/' + DOM, { waitUntil: 'domcontentloaded', timeout: 60000 });
await sleep(2000);
const info = await page.evaluate(() => { const j = JSON.parse(document.querySelector('#__NEXT_DATA__').textContent); return { build: j.buildId, pages: j.props.pageProps.filters?.pagination?.totalPages, n: j.props.pageProps.businessUnit?.numberOfReviews }; });
console.log(DOM, info);
const all = [], seen = new Set();
let fails = 0;
for (let p = 1; p <= Math.min(info.pages || 1, +MAXP); p++) {
  const r = await page.evaluate(async ({ build, dom, p }) => {
    const u = `/_next/data/${build}/review/${dom}.json?businessUnit=${dom}${p > 1 ? "&page=" + p : ""}&languages=all`;
    const res = await fetch(u, { headers: { 'x-nextjs-data': '1' } });
    if (!res.ok) return { status: res.status };
    const j = await res.json();
    return { status: 200, reviews: (j.pageProps?.reviews || []).map(v => ({ id: v.id, note: v.rating, titre: v.title, texte: v.text, date: v.dates?.publishedDate, experience: v.dates?.experiencedDate, pays: v.consumer?.countryCode, reponse: v.reply?.message || null })), redirect: j.pageProps?.__N_REDIRECT || null };
  }, { build: info.build, dom: DOM, p });
  if (r.status !== 200 || !r.reviews?.length) { console.log('page', p, 'stop', r.status, r.redirect || ''); if (++fails >= 2) break; await sleep(4000); continue; }
  fails = 0;
  for (const v of r.reviews) if (!seen.has(v.id)) { seen.add(v.id); all.push(v); }
  if (p % 20 === 0) { console.log('page', p, 'avis', all.length); fs.writeFileSync(out, JSON.stringify({ domaine: DOM, collecte: new Date().toISOString(), total_annonce: info.n, avis: all }, null, 1)); }
  await sleep(400 + Math.random() * 500);
}
fs.writeFileSync(out, JSON.stringify({ domaine: DOM, collecte: new Date().toISOString(), total_annonce: info.n, avis: all }, null, 1));
console.log(DOM, 'FINI', all.length, 'avis ->', out);
await b.close();
