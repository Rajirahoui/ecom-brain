// Reddit via old.reddit.com en HTML, depuis le Chrome 9251 (les points d'accès .json renvoient 403 « network security »).
// Sortie : reddit.json = [{id, lang, sub, titre, texte, ncom, url, commentaires:[{texte, score}]}]
import { createRequire } from 'node:module';
import fs from 'node:fs';
const require = createRequire('C:/Users/redle/.claude/tools/chatgpt-auto/node_modules/');
const { chromium } = require('playwright-core');
const sleep = ms => new Promise(r => setTimeout(r, ms));
const FR = ['tabouret de bar', 'tabourets de bar', 'chaise de bar', 'chaises de bar', 'tabourets cuisine', 'tabouret ilot', 'ilot central tabouret', 'ilot central cuisine', 'plan snack cuisine', 'bar cuisine ouverte', 'hauteur tabouret', 'chaises hautes cuisine', 'tabourets'];
const EN = ['bar stools', 'counter stools', 'kitchen island stools', 'stools for island', 'counter height stools', 'bar stool recommendation', 'uncomfortable bar stools', 'bar stools wobble'];
const KEEP = /tabouret|chaises? (de bar|haute)|îlot|ilot|snack|stool/i;
const FRTXT = /[éèàçùê]|\b(le|la|les|des|une|est|pour|mon|ma|avec|cuisine)\b/i;
const b = await chromium.connectOverCDP('http://127.0.0.1:9251');
const page = await b.contexts()[0].newPage();
const posts = new Map();
for (const [q, lang, maxp] of [...FR.map(q => [q, 'fr', 2]), ...EN.map(q => [q, 'en', 3])]) {
  let url = `https://old.reddit.com/search?q=${encodeURIComponent(q)}&sort=relevance&t=all&type=link`;
  for (let p = 0; p < maxp && url; p++) {
    try { await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 }); } catch { break; }
    await sleep(1800 + Math.random() * 1500);
    const r = await page.evaluate(() => ({
      items: [...document.querySelectorAll('.search-result-link')].map(e => ({
        id: (e.getAttribute('data-fullname') || '').replace('t3_', ''),
        titre: e.querySelector('a.search-title')?.innerText || '',
        sub: e.querySelector('a.search-subreddit-link')?.innerText.replace(/^r\//, '') || '',
        extrait: e.querySelector('.search-result-body')?.innerText || '',
        ncom: parseInt((e.querySelector('a.search-comments')?.innerText || '0').replace(/\D/g, '')) || 0,
        url: e.querySelector('a.search-title')?.href || '' })),
      next: document.querySelector('.nextprev a[rel~="next"]')?.href || null }));
    for (const it of r.items) {
      const txt = it.titre + ' ' + it.extrait;
      if (!it.id || !KEEP.test(txt)) continue;
      if (lang === 'fr' && !FRTXT.test(txt)) continue;
      if (!posts.has(it.id)) posts.set(it.id, { ...it, lang, requete: q });
    }
    url = r.next;
  }
  console.log(q, '-> fils', posts.size);
}
const list = [...posts.values()];
fs.writeFileSync('reddit.json', JSON.stringify(list, null, 1));
const todo = [...list.filter(p => p.lang === 'fr'), ...list.filter(p => p.lang === 'en').sort((a, b) => b.ncom - a.ncom).slice(0, 100)];
let i = 0;
for (const p of todo) {
  try {
    await page.goto(p.url.replace('www.reddit.com', 'old.reddit.com') + '?limit=500&sort=top', { waitUntil: 'domcontentloaded', timeout: 60000 });
    await sleep(1500 + Math.random() * 1500);
    const r = await page.evaluate(() => ({
      texte: document.querySelector('.thing.link .usertext-body .md')?.innerText || '',
      date: document.querySelector('.thing.link time')?.getAttribute('datetime')?.slice(0, 10) || '',
      com: [...document.querySelectorAll('.commentarea .thing.comment')].map(c => ({
        texte: c.querySelector(':scope > .entry .usertext-body .md')?.innerText || '',
        score: parseInt(c.querySelector(':scope > .entry .score.unvoted')?.getAttribute('title') || '0') })).filter(c => c.texte) }));
    p.texte = r.texte; p.date = r.date; p.commentaires = r.com;
  } catch (e) { p.erreur = e.message.slice(0, 60); }
  if (++i % 20 === 0) { console.log('fils lus', i, '/', todo.length); fs.writeFileSync('reddit.json', JSON.stringify(list, null, 1)); }
}
fs.writeFileSync('reddit.json', JSON.stringify(list, null, 1));
console.log('FINI', list.length, 'fils,', list.filter(p => p.lang === 'fr').length, 'FR,', list.reduce((s, p) => s + (p.commentaires?.length || 0), 0), 'commentaires');
await page.close(); await b.close();
