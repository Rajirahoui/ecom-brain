// Forums FR (Forum Construire, Houzz, forums déco/brico) trouvés par Bing, lus dans le Chrome 9251.
// Sortie : forums.json = [{requete, url, titre, messages:[texte]}]
import { createRequire } from 'node:module';
import fs from 'node:fs';
const require = createRequire('C:/Users/redle/.claude/tools/chatgpt-auto/node_modules/');
const { chromium } = require('playwright-core');
const sleep = ms => new Promise(r => setTimeout(r, ms));
const Q = ['forumconstruire tabouret ilot', 'forumconstruire tabourets de bar', 'forumconstruire hauteur ilot tabourets', 'forumconstruire ilot central chaises hautes', 'forumconstruire bar cuisine ouverte tabourets',
  'houzz discussion tabourets ilot', 'houzz tabourets de bar hauteur', 'houzz chaises de bar cuisine conseil', 'forum tabouret de bar avis', 'forum quelle hauteur tabouret ilot central',
  'forum tabourets de bar confortables', 'forum tabouret de bar velours avis', 'forum tabourets ilot enfants', 'doctissimo forum tabourets de bar', 'forum tabouret de bar trop haut', 'forum tabouret de bar pivotant vérin descend', 'forum tabourets de bar qui rayent le parquet', 'forum déco tabourets îlot choix'];
const SKIP = /bing\.com|by-crea|westwing|sklum|drawer|vente-unique|kave|made|4-pieds|chaisier|dimehouse|heth|maisonpavane|alinea|castorama|but\.|microsoft|amazon\.|ikea\.|leroymerlin|conforama|cdiscount|maisonsdumonde|pinterest|youtube|facebook|instagram|mondedutabouret|tabouret\.fr|sweeek|but\.fr|manomano|darty|fnac|leboncoin/i;
const b = await chromium.connectOverCDP('http://127.0.0.1:9251');
const page = await b.contexts()[0].newPage();
const urls = new Map();
for (const q of Q) {
  for (const first of [1, 11]) {
    await page.goto(`https://www.bing.com/search?q=${encodeURIComponent(q)}&setlang=fr&cc=FR&first=${first}`, { waitUntil: 'domcontentloaded', timeout: 45000 }).catch(() => {});
    await sleep(2500 + Math.random() * 2000);
    const r = await page.evaluate(() => [...document.querySelectorAll('li.b_algo h2 a')].map(a => {
      let h = a.href;
      try { const u = new URL(h); const p = u.searchParams.get('u'); if (u.hostname.endsWith('bing.com') && p) { const b = p.slice(2).replace(/-/g, '+').replace(/_/g, '/'); h = decodeURIComponent(escape(atob(b + '==='.slice((b.length + 3) % 4)))); } } catch (e) {}
      return [h, a.innerText.trim()]; }));
    for (const [u, t] of r) if (!SKIP.test(u) && !urls.has(u)) urls.set(u, { requete: q, url: u, titre: t });
  }
  console.log(q, '-> urls', urls.size);
}
const out = [];
for (const it of urls.values()) {
  try {
    await page.goto(it.url, { waitUntil: 'domcontentloaded', timeout: 40000 }); await sleep(2500 + Math.random() * 1500);
    it.messages = await page.evaluate(() => {
      const sel = '.postbody .content, .post-content, .message-content, .messageText, .comment-body, .hz-discussion-comment, [class*="comment__body"], [class*="commentBody"], [class*="post-body"], [class*="message-body"], article p, .content p';
      let L = [...document.querySelectorAll(sel)].map(e => e.innerText.replace(/\s+/g, ' ').trim()).filter(t => t.length > 50);
      if (L.length < 2) L = [...document.querySelectorAll('p, li, div')].filter(e => e.children.length < 4).map(e => e.innerText.replace(/\s+/g, ' ').trim()).filter(t => t.length > 80 && t.length < 3000);
      return [...new Set(L)].slice(0, 150);
    });
    it.titre_page = await page.title();
    out.push(it);
  } catch (e) { it.erreur = e.message.slice(0, 60); out.push(it); }
  if (out.length % 10 === 0) { fs.writeFileSync('forums.json', JSON.stringify(out, null, 1)); console.log('lus', out.length, '/', urls.size); }
}
fs.writeFileSync('forums.json', JSON.stringify(out, null, 1));
console.log('FINI', out.length, 'pages,', out.reduce((s, x) => s + (x.messages?.length || 0), 0), 'messages');
await page.close(); await b.close();
