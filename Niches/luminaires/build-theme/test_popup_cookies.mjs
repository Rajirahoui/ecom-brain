// Banc d'essai de l'ouverture du popup Klaviyo, 20 s apres le choix des cookies (2026-10-04).
// Hors ligne : les scripts de theme/snippets/estrora-cookies.liquid et estrora-popup-klaviyo.liquid
// tournent sur une page locale, Shopify et Klaviyo sont simules, l'horloge est celle de Playwright.
// Aucune requete vers la boutique : un exces de requetes a deja fait limiter la connexion de Raji.
// Lancer : node Niches/luminaires/build-theme/test_popup_cookies.mjs
import { chromium } from '/Users/redle/.claude/mcp-servers/playwright-google/node_modules/playwright/index.mjs';
import http from 'node:http';
import fs from 'node:fs';

const snippet = nom => fs.readFileSync(new URL(`../theme/snippets/${nom}.liquid`, import.meta.url), 'utf8')
  .replace(/\{%-? comment -?%\}[\s\S]*?\{%-? endcomment -?%\}/g, '');
const page = `<!doctype html><html><head><meta charset="utf-8"><style>[hidden]{display:none}</style>
<script>
  window.__ouvertures = [];
  window._klOnsite = { push: function (a) { window.__ouvertures.push(a); } };
  window.Shopify = { loadFeatures: function (f, cb) {
    var consent = JSON.parse(localStorage.getItem('test_consent') || '{}');
    window.Shopify.customerPrivacy = {
      currentVisitorConsent: function () { return consent; },
      setTrackingConsent: function (c, fin) { var v = c.marketing ? 'yes' : 'no';
        localStorage.setItem('test_consent', JSON.stringify({ analytics: v, marketing: v })); fin(); }
    };
    setTimeout(function () { cb(); }, 50);
  } };
</script></head><body>
<a href="#" data-e-ck-ouvrir>Gérer les cookies</a>
<div data-panier hidden>tiroir</div>
<div data-lk hidden>chat Luckas</div>
${snippet('estrora-cookies')}
${snippet('estrora-popup-klaviyo')}
</body></html>`;

const serveur = http.createServer((req, res) => {
  res.setHeader('content-type', 'text/html; charset=utf-8');
  res.end(page);
}).listen(0);
const base = 'http://localhost:' + serveur.address().port;
const browser = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });

const R = {}; let ko = 0;
const verifier = (nom, ok, detail) => { R[nom] = ok ? 'ok' : 'ECHEC ' + JSON.stringify(detail); if (!ok) ko++; };

// Un visiteur neuf par scenario. `avant` prepare le stockage et les cookies avant le premier chargement.
async function visiteur(chemin = '/', avant) {
  const ctx = await browser.newContext();
  const p = await ctx.newPage();
  await p.clock.install({ time: new Date('2026-10-04T12:00:00Z') });
  if (avant) await avant(ctx, p);
  await p.goto(base + chemin);
  await p.clock.runFor(200);
  return { ctx, p, ouvertures: () => p.evaluate(() => window.__ouvertures.length) };
}
const bandeauOuvert = p => p.evaluate(() => !!document.querySelector('#e-ck[data-ouvert]'));

// 1. Bandeau sans reponse : rien, meme au bout d'une minute.
{
  const v = await visiteur();
  const ouvert = await bandeauOuvert(v.p);
  await v.p.clock.runFor(60000);
  verifier('1 bandeau ouvert, sans reponse : pas de popup', ouvert && await v.ouvertures() === 0, { ouvert, n: await v.ouvertures() });
  await v.ctx.close();
}

// 2. Accepter, puis 20 s : une ouverture, pas avant, une seule, sur le bon formulaire.
{
  const v = await visiteur();
  await v.p.clock.runFor(30000);
  await v.p.click('[data-ck="tout"]');
  await v.p.clock.runFor(19000);
  const a19 = await v.ouvertures();
  await v.p.clock.runFor(1500);
  const a20 = await v.ouvertures();
  await v.p.clock.runFor(60000);
  const appel = await v.p.evaluate(() => window.__ouvertures[0]);
  verifier('2 accepter : rien a 19 s, popup a 20 s, une seule fois', a19 === 0 && a20 === 1 && await v.ouvertures() === 1 &&
    appel[0] === 'openForm' && appel[1] === 'VRC2kS', { a19, a20, appel });
  await v.ctx.close();
}

// 3. Refuser compte aussi comme un choix.
{
  const v = await visiteur();
  await v.p.click('[data-ck="rien"]');
  await v.p.clock.runFor(20500);
  verifier('3 refuser : popup a 20 s', await v.ouvertures() === 1, { n: await v.ouvertures() });
  await v.ctx.close();
}

// 4. Cookies deja choisis lors d'une visite precedente : 20 s apres l'arrivee.
{
  const v = await visiteur('/', ctx => ctx.addInitScript(() => localStorage.setItem('estrora_cookies_v1', '1')));
  const ouvert = await bandeauOuvert(v.p);
  await v.p.clock.runFor(19000);
  const a19 = await v.ouvertures();
  await v.p.clock.runFor(1500);
  verifier('4 deja choisi : pas de bandeau, popup a 20 s', !ouvert && a19 === 0 && await v.ouvertures() === 1, { ouvert, a19, n: await v.ouvertures() });
  await v.ctx.close();
}

// 5. Changement de page a 12 s : le compte continue, popup 8 s apres l'arrivee sur la nouvelle page.
{
  const v = await visiteur();
  await v.p.click('[data-ck="tout"]');
  await v.p.clock.runFor(12000);
  await v.p.reload();
  await v.p.clock.runFor(7000);
  const a7 = await v.ouvertures();
  await v.p.clock.runFor(1500);
  verifier('5 changement de page a 12 s : popup 8 s apres', a7 === 0 && await v.ouvertures() === 1, { a7, n: await v.ouvertures() });
  await v.ctx.close();
}

// 6. Changement de page a 19 s : l'heure passe pendant le chargement, le popup attend 5 s.
{
  const v = await visiteur();
  await v.p.click('[data-ck="tout"]');
  await v.p.clock.runFor(19000);
  await v.p.reload();
  await v.p.clock.runFor(2000);
  const a2 = await v.ouvertures();
  await v.p.clock.runFor(3500);
  verifier('6 changement de page a 19 s : popup 5 s apres', a2 === 0 && await v.ouvertures() === 1, { a2, n: await v.ouvertures() });
  await v.ctx.close();
}

// 7. Deja ouvert dans la session : pas de deuxieme ouverture sur la page suivante.
{
  const v = await visiteur();
  await v.p.click('[data-ck="tout"]');
  await v.p.clock.runFor(21000);
  const avant = await v.ouvertures();
  await v.p.reload();
  await v.p.clock.runFor(60000);
  verifier('7 une seule ouverture par session', avant === 1 && await v.ouvertures() === 0, { avant, apres: await v.ouvertures() });
  await v.ctx.close();
}

// 8. Ferme il y a 3 jours (structure lue sur estrora.com le 2026-10-04) : rien. Ferme il y a 31 jours : popup.
for (const [jours, attendu] of [[3, 0], [31, 1]]) {
  const v = await visiteur('/', ctx => ctx.addInitScript(j => {
    localStorage.setItem('estrora_cookies_v1', '1');
    const t = Math.floor(Date.now() / 1000) - j * 86400;
    localStorage.setItem('klaviyoOnsite', JSON.stringify({ viewedForms: { modal: { disabledForms: { VRC2kS: { lastCloseTime: t } }, viewedForms: {}, disabledTeasers: {} } } }));
  }, jours));
  await v.p.clock.runFor(21000);
  verifier(`8 popup ferme il y a ${jours} j : ${attendu ? 'popup' : 'rien'}`, await v.ouvertures() === attendu, { n: await v.ouvertures() });
  await v.ctx.close();
}

// 9. Visiteur connu de Klaviyo (vient d'un mail) : rien. Visiteur anonyme avec cookie Klaviyo : popup.
for (const [nom, contenu, attendu] of [['connu', { cid: 'x', $exchange_id: 'abc' }, 0], ['anonyme', { cid: 'x' }, 1]]) {
  const v = await visiteur('/', async ctx => {
    await ctx.addInitScript(() => localStorage.setItem('estrora_cookies_v1', '1'));
    await ctx.addCookies([{ name: '__kla_id', value: Buffer.from(JSON.stringify(contenu)).toString('base64'), url: base }]);
  });
  await v.p.clock.runFor(21000);
  verifier(`9 visiteur ${nom} : ${attendu ? 'popup' : 'rien'}`, await v.ouvertures() === attendu, { n: await v.ouvertures() });
  await v.ctx.close();
}

// 10. Tiroir panier ouvert a l'heure dite : le popup attend sa fermeture.
{
  const v = await visiteur('/', ctx => ctx.addInitScript(() => localStorage.setItem('estrora_cookies_v1', '1')));
  await v.p.clock.runFor(15000);
  await v.p.evaluate(() => { document.querySelector('[data-panier]').hidden = false; });
  await v.p.clock.runFor(30000);
  const pendant = await v.ouvertures();
  await v.p.evaluate(() => { document.querySelector('[data-panier]').hidden = true; });
  await v.p.clock.runFor(3500);
  verifier('10 tiroir panier ouvert : attend sa fermeture', pendant === 0 && await v.ouvertures() === 1, { pendant, n: await v.ouvertures() });
  await v.ctx.close();
}

// 11. Page panier : rien.
{
  const v = await visiteur('/cart', ctx => ctx.addInitScript(() => localStorage.setItem('estrora_cookies_v1', '1')));
  await v.p.clock.runFor(60000);
  verifier('11 page /cart : rien', await v.ouvertures() === 0, { n: await v.ouvertures() });
  await v.ctx.close();
}

// 12. Le bandeau garde ses boutons et enregistre toujours le choix.
{
  const v = await visiteur();
  await v.p.click('[data-ck="tout"]');
  const etat = await v.p.evaluate(() => ({ ferme: !document.querySelector('#e-ck[data-ouvert]'),
    memoire: localStorage.getItem('estrora_cookies_v1'), consent: localStorage.getItem('test_consent') }));
  verifier('12 bandeau : se ferme et enregistre le choix', etat.ferme && etat.memoire === '1' && /yes/.test(etat.consent), etat);
  await v.ctx.close();
}

// 13. Chat Luckas ouvert : le popup attend que le client le ferme, puis s'ouvre.
{
  const v = await visiteur();
  await v.p.evaluate(() => { document.querySelector('[data-lk]').hidden = false; });
  await v.p.click('[data-ck="tout"]');
  await v.p.clock.runFor(30000);
  const pendant = await v.ouvertures();
  await v.p.evaluate(() => { document.querySelector('[data-lk]').hidden = true; });
  await v.p.clock.runFor(3500);
  verifier('13 chat Luckas ouvert : le popup attend sa fermeture', pendant === 0 && await v.ouvertures() === 1, { pendant, apres: await v.ouvertures() });
  await v.ctx.close();
}

await browser.close();
serveur.close();
for (const [k, v] of Object.entries(R)) console.log((v === 'ok' ? 'ok     ' : 'ECHEC  ') + k + (v === 'ok' ? '' : '  ' + v.slice(6)));
console.log(ko ? `\n${ko} echec(s)` : '\ntout passe');
process.exit(ko ? 1 : 0);
