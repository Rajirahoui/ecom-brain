// Reddit par pages HTML (old.reddit) depuis le Chrome « recherche persona » (port 9290).
// Usage : node reddit-html.mjs <sortie.json> recherche
//         node reddit-html.mjs <sortie.json> fils <liens.txt>
import { chromium } from 'file:///C:/Users/redle/AppData/Local/npm-cache/_npx/9833c18b2d85bc59/node_modules/playwright-core/index.mjs';
import fs from 'node:fs';

const [, , sortie, mode, fichierFils] = process.argv;
const pause = (a, b) => new Promise(r => setTimeout(r, a + Math.floor(Math.random() * (b - a))));

const REQUETES = [
  'led drawing board', 'light up drawing board', 'glow drawing board kids', 'crayola light board', 'neon led writing board',
  'screen time toddler bored', 'took away ipad bored', 'screen free activities 4 year old', 'independent play while I cook',
  'only plays for 5 minutes', 'replace screen time with', 'quiet time activities preschooler', 'screen free christmas gift',
  'gift for 5 year old who loves drawing', 'gift grandkids no screens',
  'écrans enfant', 'tablette enfant 4 ans', 'activité sans écran',
];

const browser = await chromium.connectOverCDP('http://127.0.0.1:9290');
const ctx = browser.contexts()[0];
const page = await ctx.newPage();
const out = [];

if (mode === 'recherche') {
  for (const q of REQUETES) {
    const u = 'https://old.reddit.com/search?q=' + encodeURIComponent(q) + '&sort=relevance&t=all';
    let st = null;
    try { const r = await page.goto(u, { waitUntil: 'domcontentloaded', timeout: 45000 }); st = r?.status(); } catch (e) { st = 'err'; }
    await pause(2000, 3500);
    const d = await page.evaluate(() => ({
      titre: document.title,
      posts: [...document.querySelectorAll('.search-result-link')].map(r => ({
        t: r.querySelector('.search-title')?.innerText || '',
        p: (r.querySelector('a.search-title')?.getAttribute('href') || '').replace(/^https?:\/\/(old|www)\.reddit\.com/, ''),
        n: parseInt((r.querySelector('.search-comments')?.innerText || '0').replace(/[^\d]/g, '')) || 0,
        s: r.querySelector('.search-score')?.innerText || '',
        sub: r.querySelector('.search-subreddit-link')?.innerText || '',
        date: r.querySelector('time')?.getAttribute('datetime')?.slice(0, 10) || '',
      })),
      debut: document.body.innerText.slice(0, 160),
    })).catch(e => ({ posts: [], debut: String(e).slice(0, 100) }));
    out.push({ q, status: st, ...d });
    console.log(q, st, d.posts.length, d.posts.length ? '' : d.debut.replace(/\n/g, ' '));
    await pause(4000, 7000);
  }
} else if (mode === 'fils') {
  const liens = fs.readFileSync(fichierFils, 'utf8').split(/\r?\n/).map(s => s.trim()).filter(Boolean);
  for (const l of liens) {
    const u = 'https://old.reddit.com' + l + (l.includes('?') ? '&' : '?') + 'sort=top&limit=200';
    let st = null;
    try { const r = await page.goto(u, { waitUntil: 'domcontentloaded', timeout: 45000 }); st = r?.status(); } catch (e) { st = 'err'; }
    await pause(2500, 4000);
    const d = await page.evaluate(() => {
      const post = document.querySelector('#siteTable .thing.link');
      const coms = [...document.querySelectorAll('.commentarea .thing.comment')].map(c => ({
        s: parseInt(c.getAttribute('data-score') || (c.querySelector('.score.unvoted')?.getAttribute('title') || '0')) || 0,
        prof: c.closest('.child') ? (c.parentElement.closest('.thing.comment') ? (c.parentElement.parentElement.closest('.thing.comment')?.parentElement.closest('.thing.comment') ? 2 : 1) : 0) : 0,
        x: (c.querySelector(':scope > .entry .md')?.innerText || '').slice(0, 1500),
      })).filter(c => c.x);
      return {
        sub: post?.getAttribute('data-subreddit') || '',
        t: post?.querySelector('a.title')?.innerText || document.title,
        self: (post?.querySelector('.usertext-body .md')?.innerText || '').slice(0, 2500),
        n: parseInt(post?.getAttribute('data-comments-count') || '0'),
        coms,
      };
    }).catch(e => ({ err: String(e).slice(0, 100), coms: [] }));
    d.coms.sort((a, b) => b.s - a.s);
    d.coms = d.coms.slice(0, 45);
    out.push({ lien: l, status: st, ...d });
    console.log(l.slice(0, 90), st, d.coms.length);
    await pause(5000, 8000);
  }
}
fs.writeFileSync(sortie, JSON.stringify(out, null, 1), 'utf8');
await page.close();
process.exit(0); // pas de browser.close() : le Chrome reste ouvert
