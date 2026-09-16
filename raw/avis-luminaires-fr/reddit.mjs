// Collecte Reddit via le Chrome deja ouvert et authentifie (CDP 9222), en passant par l'API JSON.
import { chromium } from 'playwright-core';
import fs from 'node:fs';

const RECHERCHES = [
  ['HomeImprovement', 'pendant light size dining table'],
  ['HomeImprovement', 'light fixture too small'],
  ['HomeDecorating',  'pendant light dining table size'],
  ['InteriorDesign',  'dining light fixture size'],
  ['DIY',             'install light fixture problem'],
  ['malelivingspace', 'lighting mistake'],
  ['Renovations',     'lighting regret'],
  ['HomeImprovement', 'wall sconce install'],
  ['all',             'pendant light too small regret'],
  ['all',             'dining room chandelier size mistake'],
];
const PAUSE = (ms) => new Promise(r => setTimeout(r, ms));

const nav = await chromium.connectOverCDP('http://localhost:9222');
const ctx = nav.contexts()[0];
const page = await ctx.newPage();
// le fetch doit partir de l'origine reddit.com, sinon il est cross-origin
await page.goto('https://www.reddit.com/', { waitUntil: 'domcontentloaded', timeout: 60000 });
await PAUSE(2000);

async function json(url) {
  const r = await page.evaluate(async (u) => {
    const res = await fetch(u, { credentials: 'include', headers: { accept: 'application/json' } });
    if (!res.ok) return { __err: res.status };
    return res.json();
  }, url);
  return r;
}

const fils = new Map();
for (const [sub, q] of RECHERCHES) {
  const base = sub === 'all'
    ? `https://www.reddit.com/search.json?q=${encodeURIComponent(q)}&limit=25&sort=relevance`
    : `https://www.reddit.com/r/${sub}/search.json?q=${encodeURIComponent(q)}&restrict_sr=1&limit=25&sort=relevance`;
  const d = await json(base);
  if (d.__err) { console.error(`  r/${sub} "${q}" -> HTTP ${d.__err}`); await PAUSE(1200); continue; }
  const posts = (d?.data?.children || []).map(c => c.data).filter(p => p.num_comments >= 3);
  posts.slice(0, 6).forEach(p => fils.set(p.permalink, { sub: p.subreddit, titre: p.title, self: p.selftext || '', n: p.num_comments, score: p.score }));
  console.error(`  r/${sub} "${q}" -> ${posts.length} fils`);
  await PAUSE(1400);
}
console.error(`\n${fils.size} fils retenus\n`);

const tout = [];
for (const [permalink, meta] of fils) {
  const d = await json(`https://www.reddit.com${permalink}.json?limit=60&sort=top`);
  if (d.__err || !Array.isArray(d)) { console.error(`  ${permalink.slice(0, 55)} -> echec`); await PAUSE(1200); continue; }
  const coms = [];
  const walk = (n) => {
    if (!n || !n.data) return;
    if (n.data.body && n.data.body.length > 60) coms.push({ score: n.data.score, texte: n.data.body.replace(/\s+/g, ' ').trim() });
    const r = n.data.replies;
    if (r && r.data && r.data.children) r.data.children.forEach(walk);
  };
  (d[1]?.data?.children || []).forEach(walk);
  coms.sort((a, b) => b.score - a.score);
  tout.push({ ...meta, permalink, commentaires: coms.slice(0, 15) });
  console.error(`  ${meta.sub.padEnd(18)} ${coms.length.toString().padStart(3)} com  ${meta.titre.slice(0, 60)}`);
  await PAUSE(1500);
}

fs.writeFileSync('reddit-fils.json', JSON.stringify(tout, null, 1));
const nc = tout.reduce((a, f) => a + f.commentaires.length, 0);
console.error(`\nTOTAL ${tout.length} fils, ${nc} commentaires -> reddit-fils.json`);
await page.close();
await nav.close();
