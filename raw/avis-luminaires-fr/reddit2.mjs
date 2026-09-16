// Vague 2 Reddit : requetes ciblees sur les douleurs identifiees, filtrage strict, extraction des verbatims.
import { chromium } from 'playwright-core';
import fs from 'node:fs';

const SUBS = ['HomeImprovement', 'DIY', 'InteriorDesign', 'HomeDecorating', 'electricians', 'Renovations', 'AskElectricians'];
const REQUETES = [
  'pendant light canopy too small ceiling hole',
  'light fixture lumens misleading not bright',
  'light fixture instructions wrong parts missing',
  'pendant light cord length shorten regret',
  'chandelier arrived damaged broken glass',
  'cheap light fixture looks bad in person',
  'sconce no junction box install',
  'dining room light fixture regret',
  'light fixture bulb does not fit socket too big',
  'dimmer buzzing light fixture',
];
const LUM = /\b(light|lighting|fixture|pendant|sconce|chandelier|lamp|bulb|canopy|luminaire)/i;
const PAUSE = (ms) => new Promise(r => setTimeout(r, ms));

const nav = await chromium.connectOverCDP('http://localhost:9222');
const page = await nav.contexts()[0].newPage();
await page.goto('https://www.reddit.com/', { waitUntil: 'domcontentloaded', timeout: 60000 });
await PAUSE(1800);

const json = (u) => page.evaluate(async (url) => {
  const r = await fetch(url, { credentials: 'include', headers: { accept: 'application/json' } });
  return r.ok ? r.json() : { __err: r.status };
}, u);

const fils = new Map();
for (const q of REQUETES) {
  for (const cible of [null, 'HomeImprovement', 'DIY']) {
    const u = cible
      ? `https://www.reddit.com/r/${cible}/search.json?q=${encodeURIComponent(q)}&restrict_sr=1&limit=25&sort=relevance`
      : `https://www.reddit.com/search.json?q=${encodeURIComponent(q)}&limit=25&sort=relevance`;
    const d = await json(u);
    if (d.__err) { await PAUSE(1200); continue; }
    (d?.data?.children || []).map(c => c.data)
      .filter(p => p.num_comments >= 4 && LUM.test(p.title + ' ' + (p.selftext || '')))
      .slice(0, 5)
      .forEach(p => fils.set(p.permalink, { sub: p.subreddit, titre: p.title, self: (p.selftext || '').slice(0, 900), n: p.num_comments, requete: q }));
    await PAUSE(1300);
  }
  console.error(`  "${q}" -> ${fils.size} fils cumulés`);
}
console.error(`\n${fils.size} fils pertinents\n`);

const tout = [];
for (const [permalink, meta] of fils) {
  const d = await json(`https://www.reddit.com${permalink}.json?limit=80&sort=top`);
  if (d.__err || !Array.isArray(d)) { await PAUSE(1100); continue; }
  const coms = [];
  const walk = (n) => {
    if (!n || !n.data) return;
    const b = n.data.body;
    if (b && b.length > 80 && !b.startsWith('[removed]') && !b.startsWith('[deleted]')) coms.push({ score: n.data.score, texte: b.replace(/\s+/g, ' ').trim() });
    const r = n.data.replies;
    if (r && r.data && r.data.children) r.data.children.forEach(walk);
  };
  (d[1]?.data?.children || []).forEach(walk);
  coms.sort((a, b) => b.score - a.score);
  tout.push({ ...meta, permalink, commentaires: coms.slice(0, 20) });
  console.error(`  ${meta.sub.padEnd(18)} ${String(coms.length).padStart(3)} com  ${meta.titre.slice(0, 62)}`);
  await PAUSE(1400);
}

fs.writeFileSync('reddit-fils2.json', JSON.stringify(tout, null, 1));
console.error(`\nTOTAL ${tout.length} fils, ${tout.reduce((a, f) => a + f.commentaires.length, 0)} commentaires`);
await page.close();
await nav.close();
