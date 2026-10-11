// Banc d'essai du chat Luckas (2026-10-11), hors ligne : le snippet theme/snippets/estrora-luckas.liquid,
// le bundle theme/assets/luckas.js et la vraie base theme/assets/luckas-base.json tournent sur une page locale.
// Horloge Playwright : le rythme de frappe (jusqu'à 9 s par message) se teste sans attendre.
// Aucune requête vers la boutique : un excès de requêtes a déjà fait limiter la connexion de Raji.
// Lancer : node Niches/luminaires/build-theme/test_luckas.mjs
import { chromium } from '/Users/redle/.claude/mcp-servers/playwright-google/node_modules/playwright/index.mjs';
import http from 'node:http';
import fs from 'node:fs';

const lire = chemin => fs.readFileSync(new URL(chemin, import.meta.url), 'utf8');
const HANDLE = 'atelier-27-abat-jour-metal';
const snippet = lire('../theme/snippets/estrora-luckas.liquid')
  .replace(/\{%-? comment -?%\}[\s\S]*?\{%-? endcomment -?%\}/g, '')
  .replace(/\{%-? if template\.name == 'product' -?%\}[\s\S]*?\{%-? endif -?%\}\s*(?=<style>)/,
    `<script type="application/json" data-lk-page>{"handle":"${HANDLE}"}</script>\n`)
  .replace(/\{\{ 'luckas\.js' \| asset_url \| json \}\}/g, '"/luckas.js"')
  .replace(/\{\{ 'luckas-base\.json' \| asset_url \| json \}\}/g, '"/base.json"');
if (/\{\{|\{%/.test(snippet)) throw new Error('Balise Liquid non remplacée dans le snippet');

const page = `<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<style>
  body { margin: 0; font-family: sans-serif; min-height: 2000px; }
  .visually-hidden { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
  .estrora-barre { position: fixed; left: 0; right: 0; bottom: 0; z-index: 30; padding: 12px 16px; background: #FAF6EF; }
  .estrora-barre[hidden] { display: none; }
  .estrora-barre button { width: 100%; height: 56px; }
</style></head><body>
<div class="e-ck" id="e-ck" data-ouvert>bandeau cookies</div>
<div class="estrora-barre" data-barre><button type="button">Ajouter au panier</button></div>
${snippet}
</body></html>`;

const fichiers = {
  '/': ['text/html; charset=utf-8', page],
  '/luckas.js': ['text/javascript', lire('../theme/assets/luckas.js')],
  '/base.json': ['application/json', lire('../theme/assets/luckas-base.json')]
};
const serveur = http.createServer((req, res) => {
  const f = fichiers[req.url.split('?')[0]];
  if (!f) { res.statusCode = 404; return res.end(); }
  res.setHeader('content-type', f[0]);
  res.end(f[1]);
}).listen(0);
const base = 'http://localhost:' + serveur.address().port;
const browser = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });

let ko = 0;
const verifier = (nom, ok, detail) => {
  console.log(`${ok ? '✓' : '✗'} ${nom}${ok ? '' : ' : ' + JSON.stringify(detail)}`);
  if (!ok) ko++;
};

const ctx = await browser.newContext({ viewport: { width: 390, height: 844 } });
const p = await ctx.newPage();
const exterieures = [];
p.on('request', r => { if (!r.url().startsWith(base)) exterieures.push(r.url()); });
await p.clock.install({ time: new Date('2026-10-11T10:00:00Z') });
await p.goto(base + '/');
await p.clock.runFor(100);

const messages = () => p.$$eval('[data-lk-fil] li', l => l.map(x => ({ qui: x.className, texte: x.textContent })));
const luckas = async () => (await messages()).filter(m => m.qui.includes('luckas'));
const envoyer = async texte => { await p.fill('[data-lk-champ]', texte); await p.press('[data-lk-champ]', 'Enter'); };

// 1. Onglet caché sous le bandeau cookies, visible après le choix.
{
  const sous = await p.isHidden('[data-lk-ouvrir]');
  await p.evaluate(() => document.getElementById('e-ck').removeAttribute('data-ouvert'));
  await p.clock.runFor(100);
  verifier('1 onglet caché tant que le bandeau cookies est ouvert', sous && await p.isVisible('[data-lk-ouvrir]'), { sous });
}

// 2. Sur mobile, l'onglet ne couvre pas la barre d'achat.
{
  const a = await p.locator('[data-lk-ouvrir]').boundingBox();
  const b = await p.locator('.estrora-barre').boundingBox();
  const chevauche = a.y + a.height > b.y && a.y < b.y + b.height;
  verifier('2 onglet au-dessus de la barre d’achat collante', !chevauche, { onglet: a, barre: b });
}

// 3. Ouverture : fenêtre, focus dans le champ, en-tête honnête.
{
  await p.click('[data-lk-ouvrir]');
  await p.waitForFunction(() => !!window.Luckas);
  await p.clock.runFor(50);
  const tete = await p.textContent('.e-lk__tete');
  const focus = await p.evaluate(() => document.activeElement?.hasAttribute('data-lk-champ'));
  verifier('3 ouverture : focus dans le champ, « Luckas » et « assistant virtuel » en tête',
    await p.isVisible('[data-lk]') && focus && /Luckas/.test(tete) && /assistant virtuel/.test(tete), { tete, focus });
}

// 4. Accueil : pas avant 1,5 s, « Luckas écrit… » pendant l'attente, arrivé à 9 s au plus.
{
  await p.clock.runFor(1400);
  const tot = (await luckas()).length;
  const ecrit = await p.isVisible('[data-lk-frappe]');
  await p.clock.runFor(7700);
  const premier = await luckas();
  await p.clock.runFor(9000); // un accueil de trois phrases part en deux messages
  const accueil = (await luckas()).map(m => m.texte).join(' ');
  verifier('4 accueil après un temps de frappe, avec indicateur', tot === 0 && ecrit && premier.length >= 1, { tot, ecrit, premier });
  verifier('4 bis accueil qui nomme le produit de la page', /suspension Atelier 27/.test(accueil), accueil);
}

// 5. Question sans nommer le produit : réponse sur le produit de la page.
{
  await envoyer('elle fait quelle taille ?');
  await p.clock.runFor(20000);
  const l = await luckas();
  verifier('5 « elle fait quelle taille ? » répond pour Atelier 27', /26 cm de diamètre/.test(l.at(-1)?.texte ?? ''), l.at(-1));
}

// 6. Deux questions coup sur coup : deux réponses, dans l'ordre.
{
  const avant = (await luckas()).length;
  await envoyer('Quel est le délai de livraison ?');
  await p.clock.runFor(300);
  await envoyer('La livraison est gratuite ?');
  await p.clock.runFor(40000);
  const l = (await luckas()).slice(avant).map(m => m.texte);
  const iDelai = l.findIndex(t => /jours ouvrés/.test(t));
  const iFrais = l.findIndex(t => /offerte|gratuite|Aucun frais/.test(t));
  verifier('6 deux questions rapides : deux réponses dans l’ordre', iDelai >= 0 && iFrais > iDelai, l);
}

// 7. Hors base : repli avec un lien mail qui reprend la question.
{
  await envoyer('quel temps fait il demain');
  await p.clock.runFor(20000);
  const href = await p.$$eval('[data-lk-fil] a[href^="mailto:"]', a => a.at(-1)?.getAttribute('href') ?? '');
  verifier('7 repli : lien mailto vers contact@estrora.com avec la question',
    href.startsWith('mailto:contact@estrora.com?subject=') && decodeURIComponent(href).includes('temps fait il demain'), href);
}

// 8. Aucun bouton dans le fil.
verifier('8 aucun bouton dans le fil de messages', (await p.$$('[data-lk-fil] button')).length === 0, null);

// 9. Échap ferme et rend le focus à l'onglet.
{
  await p.press('[data-lk-champ]', 'Escape');
  await p.clock.runFor(50);
  const focus = await p.evaluate(() => document.activeElement?.hasAttribute('data-lk-ouvrir'));
  verifier('9 Échap ferme la fenêtre et rend le focus à l’onglet', await p.isHidden('[data-lk]') && focus, { focus });
}

// 10. Rechargement : l'historique revient, rien en cookie ni en localStorage.
{
  const avant = (await messages()).length;
  await p.reload();
  await p.clock.runFor(100);
  await p.evaluate(() => document.getElementById('e-ck')?.removeAttribute('data-ouvert'));
  await p.clock.runFor(100);
  await p.click('[data-lk-ouvrir]');
  await p.waitForFunction(() => !!window.Luckas);
  await p.clock.runFor(100);
  const apres = (await messages()).length;
  const traces = await p.evaluate(() => ({ cookie: document.cookie, local: Object.keys(localStorage) }));
  verifier('10 historique gardé pendant la visite, aucun cookie ni localStorage',
    apres === avant && !/luckas/i.test(traces.cookie) && !traces.local.some(k => /luckas/i.test(k)), { avant, apres, traces });
}

// 11. Aucune requête hors du serveur local.
verifier('11 aucune requête extérieure', exterieures.length === 0, exterieures);

await browser.close();
serveur.close();
if (ko) { console.log(`\n${ko} échec(s).`); process.exit(1); }
console.log('\nTout est vert.');
