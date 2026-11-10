// Banc d'essai du compteur du tiroir panier (2026-09-27), hors ligne : le script de
// theme/sections/estrora-panier.liquid tourne sur une page locale, /cart/add.js et
// /cart/clear.js sont simules. Aucune requete vers la boutique : un exces de requetes
// a deja fait limiter la connexion de Raji par Shopify.
// Lancer : node Niches/luminaires/build-theme/test_compteur_panier.mjs
import { chromium } from '/Users/redle/.claude/mcp-servers/playwright-google/node_modules/playwright/index.mjs';
import http from 'node:http';
import fs from 'node:fs';
const SECTION = new URL('../theme/sections/estrora-panier.liquid', import.meta.url);
const js = fs.readFileSync(SECTION, 'utf8').match(/<script>([\s\S]*?)<\/script>/)[1];
const corps = n => n > 0
  ? `<div class="estrora-panier__corps" data-corps data-compte="${n}"><ul><li class="estrora-panier__ligne">Pivot 350</li></ul></div><footer>pied</footer>`
  : `<div class="estrora-panier__corps" data-corps data-compte="0"><div class="estrora-panier__vide"><p>Votre panier est vide.</p></div></div>`;
const tiroir = n => `<div class="estrora estrora-panier" data-panier hidden><aside><header>Votre panier</header>
  <p class="estrora-panier__delai" data-delai role="timer" hidden><span>Votre panier est conservé encore <b data-delai-reste>10:00</b></span></p>
  <div class="estrora-panier__contenu" data-contenu>${corps(n)}</div></aside></div>`;
const page = n => `<!doctype html><html><head><style>[hidden]{display:none}</style></head><body>
  <button data-ouvre-panier>panier${n > 0 ? `<span class="estrora-entete__pastille">${n}</span>` : ''}</button>
  <form class="estrora-buy__form"><input name="id" value="1"><button class="estrora-buy__cta"><span data-cta-texte>Ajouter</span></button></form>
  ${tiroir(n)}<script>${js}</script></body></html>`;
let appels = [];
const serveur = http.createServer((req, res) => {
  const u = new URL(req.url, 'http://x');
  if (u.pathname === '/cart/clear.js') { appels.push('clear'); res.setHeader('content-type', 'application/json'); return res.end(JSON.stringify({ sections: { 'estrora-panier': tiroir(0) } })); }
  if (u.pathname === '/cart/add.js') { appels.push('add'); res.setHeader('content-type', 'application/json'); return res.end(JSON.stringify({ sections: { 'estrora-panier': tiroir(1) } })); }
  res.setHeader('content-type', 'text/html; charset=utf-8');
  res.end(page(u.searchParams.get('n') === '0' ? 0 : 1));
}).listen(0);
const base = 'http://localhost:' + serveur.address().port;
const browser = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
const ctx = await browser.newContext();
await ctx.addCookies([{ name: 'cart', value: 'jeton-A', url: base }]);
const p = await ctx.newPage();
const R = {}; let ko = 0;
const verifier = (nom, ok, detail) => { R[nom] = ok ? 'ok' : 'ECHEC ' + JSON.stringify(detail); if (!ok) ko++; };
const etat = () => p.evaluate(() => ({
  bandeau: !document.querySelector('[data-delai]').hidden,
  reste: document.querySelector('[data-delai-reste]').textContent,
  stocke: localStorage.getItem('estrora-panier-echeance'),
  compte: document.querySelector('[data-corps]').getAttribute('data-compte'),
  pastille: (document.querySelector('.estrora-entete__pastille') || {}).textContent || null,
  expire: (document.querySelector('.estrora-panier__expire') || {}).textContent || null,
}));

// 1. panier plein, rien en memoire : 10 minutes partent
await p.goto(base + '/products/x'); await p.waitForTimeout(300);
let e = await etat();
verifier('1 bandeau affiche a 10:00', e.bandeau && e.reste === '10:00', e);
verifier('1 echeance gardee avec le jeton du panier', e.stocke && JSON.parse(e.stocke).jeton === 'jeton-A', e);

// 2. recharger ne remet pas les 10 minutes
await p.evaluate(() => localStorage.setItem('estrora-panier-echeance', JSON.stringify({ fin: Date.now() + 6 * 60000 + 500, jeton: 'jeton-A' })));
await p.reload(); await p.waitForTimeout(300);
e = await etat();
verifier('2 apres rechargement, environ 06:00 et pas 10:00', ['05:59', '06:00', '06:01'].includes(e.reste), e);

// 3. echeance d'un AUTRE panier, perimee : le panier courant n'est pas vide
await p.evaluate(() => localStorage.setItem('estrora-panier-echeance', JSON.stringify({ fin: Date.now() - 60000, jeton: 'jeton-ANCIEN' })));
appels = [];
await p.reload(); await p.waitForTimeout(400);
e = await etat();
verifier('3 aucun vidage pour une echeance d\'un autre panier', !appels.includes('clear'), appels);
verifier('3 nouveau panier : 10:00', e.reste === '10:00' && JSON.parse(e.stocke).jeton === 'jeton-A', e);

// 4. a zero, le panier est vraiment vide, une seule fois, et le tiroir le dit
await p.evaluate(() => localStorage.setItem('estrora-panier-echeance', JSON.stringify({ fin: Date.now() + 1500, jeton: 'jeton-A' })));
appels = [];
await p.reload(); await p.waitForTimeout(3500);
e = await etat();
verifier('4 /cart/clear.js appele une fois', appels.filter(a => a === 'clear').length === 1, appels);
verifier('4 tiroir vide, bandeau cache', e.compte === '0' && !e.bandeau, e);
verifier('4 message d\'expiration', e.expire === 'Les 10 minutes sont écoulées : votre panier a été vidé.', e);
verifier('4 pastille de l\'en-tete retiree', e.pastille === null, e);
verifier('4 echeance effacee', e.stocke === null, e);

// 5. nouvel ajout apres expiration : 10 minutes neuves, message retire
appels = [];
await p.evaluate(() => document.querySelector('.estrora-buy__form').requestSubmit());
await p.waitForTimeout(800);
e = await etat();
verifier('5 ajout : 10:00 neuves', appels.includes('add') && e.bandeau && e.reste === '10:00', { appels, e });
verifier('5 pastille a 1', e.pastille === '1', e);
verifier('5 tiroir ouvert', await p.evaluate(() => !document.querySelector('[data-panier]').hidden), null);

// 6. panier vide au chargement : pas de bandeau, rien en memoire
await p.goto(base + '/?n=0'); await p.waitForTimeout(300);
e = await etat();
verifier('6 panier vide : pas de bandeau, echeance effacee', !e.bandeau && e.stocke === null, e);

// 7. stockage bloque : pas de compteur du tout
const p2 = await ctx.newPage();
await p2.addInitScript(() => { Storage.prototype.setItem = function(){ throw new Error('bloque'); }; });
await p2.goto(base + '/products/x'); await p2.waitForTimeout(300);
verifier('7 sans stockage, aucun bandeau', await p2.evaluate(() => document.querySelector('[data-delai]').hidden), null);

console.log(JSON.stringify(R, null, 1));
console.log(ko ? ko + ' ECHEC(S)' : 'tout vert');
await browser.close(); serveur.close();
process.exit(ko ? 1 : 0);
